import { useState } from "react";


function EmployeeRegister(){


    const [employeeId,setEmployeeId] = useState("");

    const [name,setName] = useState("");

    const [images,setImages] = useState([]);



    const uploadEmployee = async()=>{


        const formData = new FormData();


        formData.append(
            "employee_id",
            employeeId
        );


        formData.append(
            "name",
            name
        );


        images.forEach((img)=>{

            formData.append(
                "files",
                img
            );

        });



        const response = await fetch(

            "http://127.0.0.1:8000/employees/register",

            {

                method:"POST",

                body:formData

            }

        );



        const data = await response.json();


        console.log(data);


        alert(
            JSON.stringify(data)
        );


    }



return (

<div>


<h2>
Employee Registration
</h2>



<input

placeholder="Employee ID"

value={employeeId}

onChange={
e=>setEmployeeId(e.target.value)
}

/>



<br/>



<input

placeholder="Name"

value={name}

onChange={
e=>setName(e.target.value)
}

/>


<br/>


<input

type="file"

multiple

onChange={
e=>setImages(
    Array.from(e.target.files)
)
}


/>



<br/>



<button

onClick={uploadEmployee}

>

Register

</button>



</div>

)



}


export default EmployeeRegister;