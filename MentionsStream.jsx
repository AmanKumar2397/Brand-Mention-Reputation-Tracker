import React, {useEffect, useState} from 'react'
import axios from 'axios'

export default function MentionsStream(){
  const [mentions,setMentions] = useState([])
  const fetch = async ()=>{
    try{
      const r = await axios.get('http://localhost:8000/api/mentions')
      setMentions(r.data)
    }catch(e){
      console.error(e)
    }
  }
  useEffect(()=>{
    fetch()
    const t = setInterval(fetch, 5000)
    return ()=> clearInterval(t)
  },[])

  return (
    <div>
      <button onClick={fetch}>Refresh</button>
      <ul>
        {mentions.map(m=> (
          <li key={m.id} style={{border:'1px solid #ddd', margin:8, padding:8}}>
            <div><strong>{m.source}</strong> — {new Date(m.timestamp).toLocaleString()}</div>
            <div>{m.text}</div>
            <div style={{fontSize:12, color:'#666'}}>{m.sentiment?.label} ({m.sentiment?.score})</div>
          </li>
        ))}
      </ul>
    </div>
  )
}
