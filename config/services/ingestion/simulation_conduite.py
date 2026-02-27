from generateurs import generer_conducteur, generer_micro_evenements
from cassandra_writer import inserer_conducteur, inserer_session
from redis_writer import maj_score
from neo4j_writer import lier_evenements, creer_session

conducteur = generer_conducteur()
conducteur_id = inserer_conducteur(conducteur)

session_id = inserer_session(conducteur_id)

evenements = generer_micro_evenements()

maj_score(conducteur_id)
creer_session(conducteur_id, session_id)
lier_evenements(session_id, evenements)