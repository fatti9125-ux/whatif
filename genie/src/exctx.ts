import {createContext, useContext} from 'react'; import {EX, Ex} from './face';
/** expressions for the shot on screen: b Barq, y you, n Noor, a Aladdin */
export type Cue = {b?: Ex; y?: Ex; n?: Ex; a?: Ex};
export const ExCtx = createContext<Cue>({});
const M: Record<string, Ex> = {smile: EX.smile, flat: EX.neutral, sad: EX.sad, yell: EX.joy};
export const useEx = (who: keyof Cue, own?: Ex, mood = 'smile') => { const c = useContext(ExCtx); return own || c[who] || M[mood] || EX.smile; };
