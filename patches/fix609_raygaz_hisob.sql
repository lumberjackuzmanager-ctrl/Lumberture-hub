-- fix609: Райгаз — ишхона ҳисоби (брак ва расходлар), мижоз эмас (10.12, эгаси). Мижоз қарзи жамига кирмайди.
UPDATE erp_clients SET ckind='account', ckind_set=1 WHERE ext='3F' AND name='Райгаз';
