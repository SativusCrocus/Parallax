import {readFileSync} from 'node:fs'
import {runInNewContext} from 'node:vm'
import assert from 'node:assert/strict'
const code=readFileSync('public/audit.html','utf8').split('<script>')[1].split('const el=id')[0]
assert.doesNotMatch(readFileSync('public/audit.html','utf8'),/fetch\(|XMLHttpRequest|localStorage|sessionStorage|sendBeacon/)
const {phoneCheck,profileCheck,analyse,emailCheck,plans}=runInNewContext(code+';({phoneCheck,profileCheck,analyse,emailCheck,plans})',{URL})
for(const [cc,regions] of Object.entries(plans))for(const [,g,t] of regions)for(const p of [g,t])new RegExp('^(?:'+p+')$')
for(const [input,region,digits] of [['020 7946 0123','44','442079460123'],['+1 202 555 0123','44','12025550123'],['00442079460123','49','442079460123'],['0803 123 4567','234','2348031234567'],['+49 30 123456','44','4930123456']])assert.equal(phoneCheck(input,region)?.digits,digits,input)
for(const raw of ['+000','+44 20','+12345678901234567','+1 000 000 0000','abc','123'])assert.equal(phoneCheck(raw,'44'),null)
for(const v of ['a..b@example.org','@example.org','a@b','a@-test.io','a@a.io@a.io'])assert.equal(emailCheck(v),null)
const data={mail:'atlas_demo+news@example.org',user:'@atlas_demo',phone:'020 7946 0123',region:'44',bio:'Contact atlas_demo+news@example.org or +44 20 7946 0123. Find me at @atlas_demo.',links:'https://example.org/atlas_demo\nhttps://example.org/atlas_demo?x=3\nhttps://example.net/@atlas_demo\njavascript:bad'}
const rows=analyse(data)
assert.equal(rows.length,3)
assert.match(rows[0].detail,/mentions in pasted text · 1/)
assert.match(rows[1].detail,/segments · 2/)
assert.match(rows[1].detail,/Duplicates · 1/)
assert.match(rows[2].detail,/text · 1/)
for(const v of ['atlas_demo','7946','example.net'])assert.ok(!JSON.stringify(rows).includes(v))
console.log('Passed audit tests across',Object.keys(plans).length,'calling codes')
