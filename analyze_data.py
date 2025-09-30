import json
from collections import Counter

def analyze_cloud_requirements(data):
    """
    Analisa os dados das vagas para identificar exigências relacionadas à computação em nuvem.

    Args:
        data (dict): Dados das vagas extraídos do arquivo JSON.

    Returns:
        dict: Resultados da análise, incluindo a contagem de cargos, vagas, menções de computação em nuvem
              e a frequência dos provedores de nuvem mencionados.
    """
    cloud_keywords = ['AWS', 'Azure', 'Google Cloud', 'GCP', 'IBM Cloud', 'Oracle Cloud']
    cloud_providers_count = Counter()
    total_cloud_related = 0
    total_positions = len(data)
    total_jobs = 0

    for position, jobs in data.items():
        total_jobs += len(jobs)  # Contar o número total de vagas
        for job_id, job_info in jobs.items():
            description = job_info.get('description', '').lower()
            found_providers = [provider for provider in cloud_keywords if provider.lower() in description]

            if found_providers:
                total_cloud_related += 1
                cloud_providers_count.update(found_providers)

    return {
        "total_cargos": total_positions,
        "total_vagas": total_jobs,
        "vagas_com_cloud": total_cloud_related,
        "provedores_mencionados": dict(cloud_providers_count)
    }

