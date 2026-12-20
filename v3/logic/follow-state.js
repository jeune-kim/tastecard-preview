(function(g,f){const a=f();if(typeof module==='object'&&module.exports)module.exports=a;else(g.TasteCardV3 ||= {}).FollowState=a;})(typeof window!=='undefined'?window:globalThis,function(){'use strict';
function transition(status,action,actor){const rules={accept:['target','accepted'],reject:['target','rejected'],cancel:['requester','cancelled'],expire:['system','expired']};const r=Object.hasOwn(rules,action)?rules[action]:null;if(status!=='pending'||!r||actor!==r[0])throw Object.assign(new Error('Invalid transition'),{code:'permission_denied'});return r[1];}
function button({self=false,blocked=false,following=false,pendingOut=false}={}){if(self||blocked)return 'hidden';if(following)return 'following';if(pendingOut)return 'requested';return 'follow';}
function permissions(input){return {contact:input?.contact===true,allergy:input?.allergy===true};}
return {transition,button,permissions};});
