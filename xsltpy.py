#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
from lxml import etree

def transformer_xml(fichier_xml, fichier_xslt, fichier_sortie=None):
    """
    Applique une transformation XSLT à un document XML.
    
    Args:
        fichier_xml (str): Chemin vers le fichier XML d'entrée
        fichier_xslt (str): Chemin vers le fichier XSLT
        fichier_sortie (str, optional): Chemin où sauvegarder le résultat
    """
    try:
        # Chargement du document XML
        arbre_xml = etree.parse(fichier_xml)
        
        # Chargement de la feuille de style XSLT
        arbre_xslt = etree.parse(fichier_xslt)
        transformation = etree.XSLT(arbre_xslt)
        
        # Application de la transformation
        resultat = transformation(arbre_xml)
        
        # Conversion du résultat en chaîne (avec indentation)
        resultat_str = etree.tostring(resultat, pretty_print=True, 
                                    encoding='utf-8', xml_declaration=True).decode('utf-8')
        
        # Affichage ou sauvegarde
        if fichier_sortie:
            with open(fichier_sortie, 'w', encoding='utf-8') as f:
                f.write(resultat_str)
            print(f"Transformation terminée ! Résultat enregistré dans : {fichier_sortie}")
        else:
            print(resultat_str)
            
    except etree.XMLSyntaxError as e:
        print(f"Erreur de syntaxe dans le fichier XML ou XSLT : {e}")
    except etree.XSLTParseError as e:
        print(f"Erreur dans la feuille XSLT : {e}")
    except etree.XSLTApplyError as e:
        print(f"Erreur lors de l'application de la transformation : {e}")
    except FileNotFoundError as e:
        print(f"Fichier non trouvé : {e}")
    except Exception as e:
        print(f"Une erreur inattendue est survenue : {e}")

if __name__ == "__main__":
    if len(sys.argv) not in (3, 4):
        print("Utilisation : python transform_xslt.py <fichier.xml> <feuille.xslt> [fichier_sortie.html]")
        print("Exemple : python transform_xslt.py donnees.xml style.xslt resultat.html")
        sys.exit(1)
    
    xml_entree = sys.argv[1]
    xslt_feuille = sys.argv[2]
    sortie = sys.argv[3] if len(sys.argv) == 4 else None
    
    transformer_xml(xml_entree, xslt_feuille, sortie)