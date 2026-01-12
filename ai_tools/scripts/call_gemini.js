#!/usr/bin/env node

const https = require('https');
const fs = require('fs');

const GEMINI_BASE_URL = process.env.GOOGLE_GEMINI_BASE_URL || 'https://gemini.sssaicode.com/api';
const GEMINI_API_KEY = process.env.GEMINI_API_KEY;

if (!GEMINI_API_KEY) {
  console.error('Error: GEMINI_API_KEY required');
  process.exit(1);
}

const model = process.argv[2] || 'gemini-2.5-flash';
const promptFile = process.argv[3];
const pdfTextFile = process.argv[4];

if (!promptFile || !pdfTextFile) {
  console.error('Usage: node call_gemini.js <model> <prompt_file> <pdf_text_file>');
  process.exit(1);
}

const promptTemplate = fs.readFileSync(promptFile, 'utf8');
const pdfText = fs.readFileSync(pdfTextFile, 'utf8');
const fullPrompt = promptTemplate + '\n\n===PDF内容===\n' + pdfText.substring(0, 30000); // 限制长度

const url = new URL(`${GEMINI_BASE_URL}/v1beta/models/${model}:generateContent`);

const postData = JSON.stringify({
  contents: [{ parts: [{ text: fullPrompt }] }]
});

const options = {
  hostname: url.hostname,
  path: url.pathname + url.search,
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'x-goog-api-key': GEMINI_API_KEY,
    'Content-Length': Buffer.byteLength(postData)
  }
};

const req = https.request(options, (res) => {
  let data = '';
  res.on('data', (chunk) => { data += chunk; });
  res.on('end', () => {
    try {
      const result = JSON.parse(data);
      if (result.candidates && result.candidates[0]?.content?.parts) {
        console.log(result.candidates[0].content.parts[0].text);
      } else {
        console.error('Error:', data);
        process.exit(1);
      }
    } catch (e) {
      console.error('Parse error:', e);
      console.error('Response:', data);
      process.exit(1);
    }
  });
});

req.on('error', (e) => {
  console.error('Request error:', e);
  process.exit(1);
});

req.write(postData);
req.end();
