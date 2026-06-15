import { useEffect, useState } from "react"

 
function App() {
  const [message, setMessage] = useState("")

  useEffect(()=>{
    fetch("http://localhost:8000/home/")
    .then(response => response.json())
    .then(data => setMessage(data.message))

  },[])

  return (
    <>
    <div>
      <h2>{message}</h2>
    </div>
    </>
  )

}

export default App;