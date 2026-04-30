import requests
from config import Config

class MedicalAPIClient:
    """Client pour récupérer des données épidémiologiques en temps réel."""

    BASE_URL = Config.API_BASE_URL

    @staticmethod
    def get_stats_mondiales():
        """Récupère les statistiques COVID mondiales."""
        try:
            response = requests.get(f"{MedicalAPIClient.BASE_URL}/all", timeout=10)
            response.raise_for_status()
            data = response.json()
            return {
                'succes': True,
                'cas_total':    data.get('cases', 0),
                'deces_total':  data.get('deaths', 0),
                'gueris_total': data.get('recovered', 0),
                'cas_actifs':   data.get('active', 0),
                'population':   data.get('population', 0),
                'pays':         'Monde',
                'source':       'disease.sh'
            }
        except requests.exceptions.ConnectionError:
            return {'succes': False, 'erreur': 'Impossible de contacter l\'API'}
        except requests.exceptions.Timeout:
            return {'succes': False, 'erreur': 'L\'API ne répond pas (timeout)'}
        except Exception as e:
            return {'succes': False, 'erreur': str(e)}

    @staticmethod
    def get_stats_pays(pays='cameroon'):
        """Récupère les statistiques pour un pays donné."""
        try:
            response = requests.get(
                f"{MedicalAPIClient.BASE_URL}/countries/{pays}",
                timeout=10
            )
            response.raise_for_status()
            data = response.json()
            return {
                'succes': True,
                'pays':         data.get('country', pays),
                'cas_total':    data.get('cases', 0),
                'deces_total':  data.get('deaths', 0),
                'gueris_total': data.get('recovered', 0),
                'cas_actifs':   data.get('active', 0),
                'population':   data.get('population', 0),
                'source':       'disease.sh'
            }
        except requests.exceptions.HTTPError:
            return {'succes': False, 'erreur': f'Pays "{pays}" non trouvé'}
        except Exception as e:
            return {'succes': False, 'erreur': str(e)}

    @staticmethod
    def get_liste_pays():
        """Récupère la liste de tous les pays disponibles."""
        try:
            response = requests.get(
                f"{MedicalAPIClient.BASE_URL}/countries",
                params={'sort': 'cases'},
                timeout=10
            )
            response.raise_for_status()
            data = response.json()
            return {
                'succes': True,
                'pays': [
                    {
                        'nom':        p.get('country'),
                        'cas':        p.get('cases', 0),
                        'deces':      p.get('deaths', 0),
                        'population': p.get('population', 0)
                    }
                    for p in data[:20]   # top 20 pays
                ]
            }
        except Exception as e:
            return {'succes': False, 'erreur': str(e)}