import { chromium } from '@playwright/test';
import assert from 'node:assert/strict';
import {existsSync} from 'node:fs';
const browser=await chromium.launch({headless:true,executablePath:existsSync('/usr/bin/chromium')?'/usr/bin/chromium':undefined,args:['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-webgl']});
const page=await browser.newPage({viewport:{width:1440,height:1000}});const errors=[];page.on('pageerror',e=>errors.push(e.message));
await page.goto('http://127.0.0.1:3000');await page.waitForSelector('canvas');await page.waitForTimeout(2500);
await page.screenshot({path:'desktop.png',fullPage:true});
await page.getByRole('button',{name:'Vamos explorar'}).click();
await page.getByRole('button',{name:'❄ Gelo'}).click();await page.getByText('No gelo, as moléculas', {exact:false}).waitFor();
await page.getByRole('button',{name:'☀ Vapor'}).click();await page.getByText('No vapor, as moléculas', {exact:false}).waitFor();
await page.getByRole('button',{name:'Mais pertinho'}).click();
await page.getByRole('button',{name:'Juntar hidrogênio',exact:false}).click();await page.getByRole('button',{name:'Juntar hidrogênio',exact:false}).click();await page.getByText('Você montou uma molécula', {exact:false}).waitFor();
await page.getByRole('button',{name:'Mais pertinho'}).click();await page.getByText('1 / 4 descobertas',{exact:false}).waitFor();
for(const name of ['Madeira','Brinquedo','Colher']){await page.getByRole('button',{name:new RegExp(name)}).first().click();for(let i=0;i<3;i++){await page.getByRole('button',{name:i===0?'Vamos explorar':'Mais pertinho'}).click();await page.waitForTimeout(200);}}
await page.getByText('4 / 4 descobertas',{exact:false}).waitFor();await page.reload();await page.getByText('4 / 4 descobertas',{exact:false}).waitFor();
await page.setViewportSize({width:390,height:844});await page.waitForTimeout(1000);assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);await page.screenshot({path:'mobile.png',fullPage:true});
await page.getByRole('button',{name:'Guia para explorar'}).click();await page.getByRole('dialog').waitFor();await page.getByRole('button',{name:'Fechar guia'}).click();
assert.deepEqual(errors,[]);console.log('PASS: four materials, water states, assembly, discovery persistence, mobile layout and help; no browser errors.');await browser.close();
