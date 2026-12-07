import {chromium} from '@playwright/test';
import assert from 'node:assert/strict';
const browser=await chromium.launch({executablePath:'/usr/bin/chromium',headless:true,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-webgl']});
const page=await browser.newPage({viewport:{width:1400,height:1000}});let errors=[];page.on('pageerror',e=>errors.push(e.message));page.on('response',r=>{if(r.url().endsWith('.glb'))assert.equal(r.status(),200)});await page.goto('http://127.0.0.1:3000');
for(const [id,name] of [['water','Água'],['wood','Madeira'],['plastic','Brinquedo'],['metal','Colher']]){await page.getByRole('button',{name:new RegExp(name)}).first().click();await page.waitForTimeout(2000);await page.locator('.lab').screenshot({path:`art/game-${id}.png`});}
assert.deepEqual(errors,[]);await browser.close();console.log('PASS: all Blender models loaded without browser errors');
