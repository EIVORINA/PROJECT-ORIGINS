import argparse, json, uuid
from pathlib import Path
from . import DIVISIONS, protocol

def main():
    p=argparse.ArgumentParser(description='Create an offline research protocol')
    p.add_argument('--division',choices=DIVISIONS,required=True)
    p.add_argument('--question',required=True)
    args=p.parse_args()
    try: result=protocol(args.division,args.question)
    except ValueError as exc: p.error(str(exc))
    folder=Path('runs'); folder.mkdir(exist_ok=True)
    path=folder/(uuid.uuid4().hex+'.json')
    path.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(path)
if __name__=='__main__': main()
