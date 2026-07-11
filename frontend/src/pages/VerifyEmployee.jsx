import {useState} from "react";
import api from "../api/api";


function Verify(){


const [id,setId]=useState("");
const [file,setFile]=useState(null);
const [result,setResult]=useState("");



const verify=async()=>{


const form=new FormData();


form.append(
"employee_id",
id
);


form.append(
"image",
file
);



const res=await api.post(
"/employees/verify",
form
);



setResult(
JSON.stringify(res.data)
);


}



return(


<div className="container mt-4">


<h2>
Verify Employee
</h2>


<input

className="form-control mt-3"

placeholder="Employee ID"

onChange={
e=>setId(e.target.value)
}

/>



<input

className="form-control mt-3"

type="file"

onChange={
e=>setFile(e.target.files[0])
}

/>



<button

className="btn btn-success mt-3"

onClick={verify}

>

Verify

</button>



<div className="mt-3">

{result}

</div>


</div>


)


}


export default Verify;