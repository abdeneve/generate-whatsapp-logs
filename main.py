import random
from datetime import datetime, timedelta

def generate_whatsapp_logs_br(num_conversations=500):
    start_date = datetime(2025, 12, 1) # Início dos 3 meses
    clinica = "Clínica Saúde"
    
    logs = []
    
    for i in range(num_conversations):
        # 1. Paciente inicia o chat
        current_time = start_date + timedelta(days=random.randint(0, 90), hours=random.randint(8, 18))
        paciente = f"Paciente_{i}"
        logs.append(f"[{current_time.strftime('%d/%m/%Y %H:%M:%S')}] {paciente}: Olá, preciso marcar uma consulta.")
        
        # Gargalo 1: Disponibilidade da Recepcionista (70% espera horas)
        r_delay = random.random()
        if r_delay < 0.19:
            # 18% das consultas são canceladas pela demora
            current_time += timedelta(hours=random.randint(3, 8))
            logs.append(f"[{current_time.strftime('%d/%m/%Y %H:%M:%S')}] {clinica}: Desculpe a demora. Poderia me passar seu nome, data desejada e foto da carteirinha do convênio?")
            current_time += timedelta(minutes=random.randint(5, 30))
            logs.append(f"[{current_time.strftime('%d/%m/%Y %H:%M:%S')}] {paciente}: Demorou muito para responder, já agendei em outra clínica. Pode cancelar.\n")
            continue
        elif r_delay < 0.70:
            current_time += timedelta(hours=random.randint(2, 6))
            logs.append(f"[{current_time.strftime('%d/%m/%Y %H:%M:%S')}] {clinica}: Desculpe a demora. Poderia me passar seu nome, data desejada e foto da carteirinha do convênio?")
        else:
            current_time += timedelta(minutes=random.randint(5, 15))
            logs.append(f"[{current_time.strftime('%d/%m/%Y %H:%M:%S')}] {clinica}: Olá! Me passa seu nome, data desejada e qual o seu plano de saúde?")
            
        # Gargalo 2: Áudios e fotos embaçadas (60% dos casos)
        current_time += timedelta(minutes=random.randint(1, 10))
        if random.random() < 0.60:
            logs.append(f"[{current_time.strftime('%d/%m/%Y %H:%M:%S')}] {paciente}: 🎤 [Mensagem de voz: 0:{random.randint(10,40)}]")
            current_time += timedelta(minutes=1)
            logs.append(f"[{current_time.strftime('%d/%m/%Y %H:%M:%S')}] {paciente}: 📷 [Imagem anexada: carteirinha_embacada.jpg]")
            
            # Perda de contexto / Transcrição manual
            current_time += timedelta(minutes=random.randint(30, 60))
            logs.append(f"[{current_time.strftime('%d/%m/%Y %H:%M:%S')}] {clinica}: Não consigo ler a imagem nem escutar o áudio direito agora. Pode digitar o número?")
            current_time += timedelta(minutes=random.randint(2, 10))
            logs.append(f"[{current_time.strftime('%d/%m/%Y %H:%M:%S')}] {paciente}: Meu número é 123456.")
        else:
            logs.append(f"[{current_time.strftime('%d/%m/%Y %H:%M:%S')}] {paciente}: Sou o {paciente}, para sexta-feira, pela Unimed.")
            
        # Revisão de software legado e disponibilidade
        current_time += timedelta(minutes=random.randint(10, 30))
        logs.append(f"[{current_time.strftime('%d/%m/%Y %H:%M:%S')}] {clinica}: Verificando nossa agenda no sistema...")
        
        # 40% das vezes não há vaga e se propõe nova data
        current_time += timedelta(minutes=random.randint(5, 15))
        if random.random() < 0.40:
            logs.append(f"[{current_time.strftime('%d/%m/%Y %H:%M:%S')}] {clinica}: Não temos vaga para esse dia. Pode ser na próxima semana?")
            current_time += timedelta(minutes=random.randint(2, 10))
            logs.append(f"[{current_time.strftime('%d/%m/%Y %H:%M:%S')}] {paciente}: Sim, tudo bem.")
        
        # Bloqueio e inserção de pré-condições (Gargalo 3)
        current_time += timedelta(minutes=random.randint(5, 10))
        logs.append(f"[{current_time.strftime('%d/%m/%Y %H:%M:%S')}] {clinica}: Horário bloqueado. Aguarde enquanto peço a autorização no portal do plano.")
        
        current_time += timedelta(minutes=random.randint(30, 90)) # Demora manual
        logs.append(f"[{current_time.strftime('%d/%m/%Y %H:%M:%S')}] {clinica}: Tudo certo! Consulta confirmada.")
        
        # Lembrete 24h
        current_time += timedelta(days=random.randint(3, 7)) # Simulando que se passaram dias
        logs.append(f"[{current_time.strftime('%d/%m/%Y %H:%M:%S')}] {clinica}: 🔔 Lembrete: Você tem uma consulta em 24h.\n")
        
    return "\n".join(logs)

# Salvar em arquivo
with open('logs_clinica_br.txt', 'w', encoding='utf-8') as f:
    f.write(generate_whatsapp_logs_br(100)) # Mude 100 para a quantidade desejada
print("Arquivo gerado com sucesso!")