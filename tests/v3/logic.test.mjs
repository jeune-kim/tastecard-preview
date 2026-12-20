import test from 'node:test';import assert from 'node:assert/strict';import A from '../../v3/logic/allergy-state.js';import F from '../../v3/logic/follow-state.js';import S from '../../v3/logic/search-filter.js';
for(const status of ['none','listed','unknown',null])for(const allowed of [false,true])test(`allergy ${status} ${allowed} without collection`,()=>assert.deepEqual(A.project(status,['x'],allowed,false),{state:'not_disclosed'}));
test('hidden none stays hidden',()=>assert.deepEqual(A.project('none',[],false,true),{state:'not_disclosed'}));
test('explicit none',()=>assert.equal(A.label(A.project('none',[],true,true)),'없음'));
test('contradictory none fails closed',()=>assert.equal(A.project('none',['x'],true,true).state,'not_disclosed'));
test('listed empty fails closed',()=>assert.equal(A.project('listed',[],true,true).state,'not_disclosed'));
test('listed valid',()=>assert.deepEqual(A.project('listed',['x'],true,true),{state:'disclosed',items:['x']}));
test('aggregate separate',()=>assert.deepEqual(A.aggregate([{}, {state:'explicit_none'},{state:'disclosed',items:['x']}]),{not_disclosed:1,explicit_none:1,disclosed:1}));
for(const [action,actor,status] of [['accept','target','accepted'],['reject','target','rejected'],['cancel','requester','cancelled'],['expire','system','expired']]){test(action,()=>assert.equal(F.transition('pending',action,actor),status));test(action+' wrong actor',()=>assert.throws(()=>F.transition('pending',action,'other')));test(action+' terminal',()=>assert.throws(()=>F.transition('accepted',action,actor)));}
test('default permissions off',()=>assert.deepEqual(F.permissions({contact:'true'}),{contact:false,allergy:false}));
test('blocked hidden',()=>assert.equal(F.button({blocked:true,following:true}),'hidden'));
test('incoming alone does not imply following',()=>assert.equal(F.button({pendingIn:true}),'follow'));
for(const x of ['abc','a_1','a'.repeat(24)])test('valid '+x,()=>assert.equal(S.validHandle(x),true));
for(const x of ['ab','ABC','a-b','a'.repeat(25),'a@b','abc\n'])test('invalid '+JSON.stringify(x),()=>assert.equal(S.validHandle(x),false));
const entries=[{userId:'1',displayName:{ko:'홍 길동'},handle:'hong',note:'삼성',groups:[{id:'a',name:'회사'},{id:'b',name:'와인'}]},{userId:'2',displayName:{ko:'김철수'},handle:'kim',groups:[{id:'a',name:'회사'}]}];
test('name whitespace',()=>assert.equal(S.filter(entries,{query:'홍길동'}).length,1));test('private memo filter',()=>assert.equal(S.filter(entries,{query:'삼성'}).length,1));test('multi group AND',()=>assert.equal(S.filter(entries,{groupIds:['a','b']}).length,1));test('handle',()=>assert.equal(S.filter(entries,{query:'@HONG'}).length,1));
