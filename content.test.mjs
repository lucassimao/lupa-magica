import assert from 'node:assert/strict';
import {copy,stories,tips,prompts} from './src/content.ts';
assert.deepEqual(Object.keys(copy.pt).sort(),Object.keys(copy.en).sort());
for(const lang of ['pt','en']){
 for(const [key,value] of Object.entries(copy[lang])){assert.ok(value.length>0,key);if(Array.isArray(value)){assert.equal(value.length,copy[lang==='pt'?'en':'pt'][key].length,key);assert.ok(value.every(v=>typeof v==='string'&&v.trim()))}}
 for(const id of ['water','wood','plastic','metal','body']){assert.equal(stories[lang][id].length,4);assert.equal(tips[lang][id].length,5);assert.ok([...stories[lang][id],...tips[lang][id]].every(x=>x.length>20))}
 assert.equal(prompts[lang].length,5);assert.equal(copy[lang].particleTalk.length,3);
}
console.log('PASS: both languages cover every UI key, material story, level tip, question and particle explanation.');

assert.equal(copy.pt.names.length,5);assert.equal(copy.en.subs.length,5);assert.equal(copy.pt.bodyLevels.length,5);assert.equal(copy.en.bodyPrompts.length,5);
