"""Testes básicos dos resultados com o CSV real. Executar: python -m unittest discover -s tests"""
import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from analytics import load_data,indicadores,filter_data,resumir,aggregate_monthly

class TestsReais(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.df=load_data()
 def test_dimensoes(self):
  self.assertEqual(len(self.df),50000)
  self.assertEqual(len(self.df.columns.intersection(['id_transacao','data_hora','valor_transacao','contestada'])),4)
  self.assertEqual(self.df.id_transacao.duplicated().sum(),0)
 def test_total(self):
  i=indicadores(self.df)
  self.assertEqual(i['contestadas'],1008)
  self.assertAlmostEqual(i['taxa_pct'],2.016,places=4)
  self.assertAlmostEqual(i['valor_contestado'],894754.41,places=2)
 def test_canal(self):
  a=resumir(self.df,'canal');top=a.iloc[0]
  self.assertEqual(top['canal'],'telefone')
  self.assertAlmostEqual(top['taxa_pct'],4.838182,places=4)
 def test_3ds_web(self):
  s=filter_data(self.df,channels=['web'],start_date='2025-01-01',end_date='2025-03-31')
  t=filter_data(self.df,channels=['web'],start_date='2025-04-01',end_date='2025-12-31')
  self.assertEqual(len(s),1257);self.assertEqual(len(t),4193)
  self.assertAlmostEqual(indicadores(s)['taxa_pct'],3.579952,places=4)
  self.assertAlmostEqual(indicadores(t)['taxa_pct'],1.717148,places=4)
 def test_mensal_em_percentual(self):
  m=aggregate_monthly(self.df)
  self.assertEqual(len(m),24)
  self.assertAlmostEqual(m.iloc[0]['taxa_pct'],40/1759*100,places=5)
  self.assertTrue(m['taxa_pct'].between(0,100).all())

if __name__=='__main__':unittest.main()
