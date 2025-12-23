from datetime import datetime

class Etudiant:
     def __init__(self, nom, prenom, classe, id):
          self.nom = nom
          self.prenom = prenom
          self.classe = classe
          self.id = id
     
     @property
     def nom(self):
        return self.nom
    
     @nom.setter
     def nom(self, name):
          self.nom = name
    
     @property
     def prenom(self):
          return self.prenom
    
     @prenom.setter
     def prenom(self, pren):
          self.prenom = pren
        
     @property
     def classe(self):
          return self.classe
    
     @classe.setter
     def classe(self, clas):
          self.classe = clas
        
     @property
     def id(self):
          return self.id
    
     @id.setter
     def id(self, idUn):
          self.id = idUn
     
     def afficher_infos(self):
        return f"- Nom complet : {self.nom} {self.prenom} \n- Classe: {self.classe} \n- Identifiant unique : {self.id}"

class Absence :
     def __init__(self, etudiant, date, motif, statut):
          self.etudiant = etudiant
          self.date = date
          self.motif = motif
          self.statut = statut

     def afficher_absence(self):
          return f"{self.etudiant.nom} {self.etudiant.prenom} - {self.date.strftime('%Y-%m-%d')} - {self.motif} - {self.statut}"

     def modifier_absence(self, nouveau_motif, nouveau_statut):
          self.motif = nouveau_motif
          self.statut = nouveau_statut
          
class GestionAbsences:
     def __init__(self):
          self.liste_etudiants = []
          self.liste_absences = []

     def ajouter_etudiant(self, etudiant):
          self.liste_etudiants.append(etudiant)

     def supprimer_etudiant(self, id_etudiant):
          self.liste_etudiants = [e for e in self.liste_etudiants if e.id != id_etudiant]

