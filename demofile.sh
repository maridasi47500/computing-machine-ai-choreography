
mkdir templates 
python3 scaffold.py user username country_id:references phone email password
python3 scaffold.py choreography name user_id:references description
python3 scaffold.py circus_choreography choreography_id:references
python3 scaffold.py step_circus_choreograph name description circus_choreography_id:references
python3 scaffold.py dance_choreography choreography_id:references
python3 scaffold.py step_dance_choreography name description dance_choreography_id:references
python3 scaffold.py begin_sentence user_id:references content
python3 scaffold.py nextword begin_sentence_id:references content probability temperature description
python3 scaffold.py choosenextword nextword_id:references content probability temperature description
