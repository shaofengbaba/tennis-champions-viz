export const initialState=()=>({selected:[],yearFrom:1986,yearTo:2024,age:null,timeMode:'year',metric:'titles',scope:'slam',tournament:'all',surface:'all',careerMetric:'titles',surfaceMetric:'efficiency',story:'eras',detail:''});
export let state=initialState();
export function patchState(p){state={...state,...p}; if(state.tournament!=='all')state.scope='slam'; if(state.yearFrom>state.yearTo)state.yearTo=state.yearFrom; if(state.timeMode==='year')state.age=null;return state;}
export function resetState(){state=initialState();return state;}
export function selectPlayer(id,add=false){let selected=state.selected; if(add)selected=selected.includes(id)?selected.filter(x=>x!==id):[...selected,id];else selected=selected.length===1&&selected[0]===id?[]:[id];return selected;}
