# find consumer is valid or not in hdfc or icici or not
# try on your own data user input
# put data of str in int and try validate field
#  take input of data from streamlit
# import streamlit as st
# st.text_input("Enter name")
from pydantic import BaseModel,Field,EmailStr,AnyUrl,field_validator,computed_field
from typing import Dict

class Address(BaseModel):
    house_no:int
    street:str
    city:str
    country:str
    pin_code:int

    @field_validator("country")
    @classmethod
    def validate_country(cls, value):
        lis = [
    "Afghanistan", "Albania", "Algeria", "Andorra", "Angola", "Antigua and Barbuda", "Argentina", "Armenia", "Australia", "Austria",
    "Azerbaijan", "Bahamas", "Bahrain", "Bangladesh", "Barbados", "Belarus", "Belgium", "Belize", "Benin", "Bhutan",
    "Bolivia", "Bosnia and Herzegovina", "Botswana", "Brazil", "Brunei", "Bulgaria", "Burkina Faso", "Burundi", "Cabo Verde", "Cambodia",
    "Cameroon", "Canada", "Central African Republic", "Chad", "Chile", "China", "Colombia", "Comoros", "Congo", "Costa Rica",
    "Croatia", "Cuba", "Cyprus", "Czechia", "Denmark", "Djibouti", "Dominica", "Dominican Republic", "Ecuador", "Egypt",
    "El Salvador", "Equatorial Guinea", "Eritrea", "Estonia", "Eswatini", "Ethiopia", "Fiji", "Finland", "France", "Gabon",
    "Gambia", "Georgia", "Germany", "Ghana", "Greece", "Grenada", "Guatemala", "Guinea", "Guinea-Bissau", "Guyana",
    "Haiti", "Honduras", "Hungary", "Iceland", "India", "Indonesia", "Iran", "Iraq", "Ireland", "Israel",
    "Italy", "Jamaica", "Japan", "Jordan", "Kazakhstan", "Kenya", "Kiribati", "Kuwait", "Kyrgyzstan", "Laos",
    "Latvia", "Lebanon", "Lesotho", "Liberia", "Libya", "Liechtenstein", "Lithuania", "Luxembourg", "Madagascar", "Malawi",
    "Malaysia", "Maldives", "Mali", "Malta", "Marshall Islands", "Mauritania", "Mauritius", "Mexico", "Micronesia", "Moldova",
    "Monaco", "Mongolia", "Montenegro", "Morocco", "Mozambique", "Myanmar", "Namibia", "Nauru", "Nepal", "Netherlands",
    "New Zealand", "Nicaragua", "Niger", "Nigeria", "North Korea", "North Macedonia", "Norway", "Oman", "Pakistan", "Palau",
    "Palestine", "Panama", "Papua New Guinea", "Paraguay", "Peru", "Philippines", "Poland", "Portugal", "Qatar", "Romania",
    "Russia", "Rwanda", "Saint Kitts and Nevis", "Saint Lucia", "Saint Vincent and the Grenadines", "Samoa", "San Marino", "Sao Tome and Principe", "Saudi Arabia", "Senegal",
    "Serbia", "Seychelles", "Sierra Leone", "Singapore", "Slovakia", "Slovenia", "Solomon Islands", "Somalia", "South Africa", "South Korea",
    "South Sudan", "Spain", "Sri Lanka", "Sudan", "Suriname", "Sweden", "Switzerland", "Syria", "Taiwan", "Tajikistan",
    "Tanzania", "Thailand", "Timor-Leste", "Togo", "Tonga", "Trinidad and Tobago", "Tunisia", "Turkey", "Turkmenistan", "Tuvalu",
    "Uganda", "Ukraine", "United Arab Emirates", "United Kingdom", "United States", "Uruguay", "Uzbekistan", "Vanuatu", "Vatican City", "Venezuela",
    "Vietnam", "Yemen", "Zambia", "Zimbabwe"
]
        if value.lower().strip() in [elem.lower().strip() for elem in lis]:
            return value
        else:
            raise ValueError("Invalid Country")
        
    @field_validator('pin_code')
    @classmethod
    def validate_pin(cls,value):
        if 999999>=value>=100000:
            return value
        else:
            raise ValueError("Pincode is invalid it must be of 6 digits")



class Student(BaseModel):
    name:str
    age:int
    email_address:EmailStr
    website:AnyUrl
    contact_details:Dict[str,str]
    weight:float
    height:float
    married:bool
    address:Address

    @field_validator('age')
    @classmethod
    def validate_age(cls,age):
        if 18<age and age<60:
            return age
        else:
            raise ValueError("Not Valid Age")
    
    @field_validator('name')
    @classmethod
    def validate_name(cls, name):

        if len(name)<3:
            raise ValueError("Add more Chaacters")
        for elem in name:
            if elem == " ":
                continue
            if not(ord(elem.lower())>=97 and ord(elem.lower())<=122):
                raise ValueError("Only alphabets and spaces are allowed")
        return name
    
    @field_validator('contact_details')
    @classmethod
    def validate_phone(cls, value):
        lis=['6','7','8','9']
        if len(value['phone_no'])==10:
            if value['phone_no'][0] in lis:
                return value
            else:
                raise ValueError("Number Should Start with 6,7,8 or 9")
        raise ValueError("Phone no. is invalid it should have 10 digits") 
    @field_validator('weight')
    @classmethod
    def validate_weight(cls,value):
        if 150.00>=value>=40.00:
            return value
        else:
            raise ValueError("Weight invalid it should be in between 40 and 150")
    
    @field_validator('height')
    @classmethod
    def validate_height(cls,value):
        if 2.5>=value>=1:
            return value
        else:
            raise ValueError("Invalid Height in Meters")  

    @computed_field
    @property
    def bmi(self)->int:
        bmi=(self.weight/(self.height**2))
        return bmi

ady={
    'house_no':47,
    'street':"Sector 123",
    'city':'Mohali',
    'country':"united states",
    'pin_code':'140301'
}    
stud={
    'name':'Kartik Rupal',
    'age':31,
    'email_address':"rupalkartik84@gmail.com",
    'website':"https://www.kartikrupal.com",
    'contact_details':{'phone_no':'9501006759','emergency':'9646601076'},
    'weight':75,
    'height':1.9,
    'married':0,
    'address':ady,
}
st1=Student(**stud)

print(st1.bmi)



