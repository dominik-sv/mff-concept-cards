# MFF concept cards

287 cards from Kalkulus 2, Kalkulus 3 and Statistika pro finanční matematiky (NMFM301).

Importance I = 0.30·L + 0.25·S + 0.25·E + 0.20·Q (L landmark, S structural, E exam, Q quant; each 1–5).
The widget shows card i with probability ∝ I² · min(t / 2^b, 3) (b = memory box, t = days since last seen).

## Kalkulus 3 (136)

<a id="k3-01"></a>
### k3-01 · Definice · Metrika, metrický prostor
*I = 3.55 (L3 S5 E4 Q2)*  

Nechť X je množina a ρ: X × X → [0, ∞) je funkce splňující  
(i) pro x, y ∈ X je ρ(x, y) = 0 právě tehdy, když x = y,  
(ii) pro x, y ∈ X je ρ(x, y) = ρ(y, x),  
(iii) pro x, y, z ∈ X je ρ(x, z) ≤ ρ(x, y) + ρ(y, z).  
Potom ρ nazýváme metrikou na X a dvojici (X, ρ) metrickým prostorem.  
Příklady: |x − y| na ℝ; eukleidovská a maximová metrika na ℝⁿ; supremová metrika ρ_sup(f, g) = sup_{x∈[a,b]} |f(x) − g(x)| na C([a, b]).

<a id="k3-02"></a>
### k3-02 · Definice · Otevřená koule, vnitřní bod, otevřená množina, vnitřek
*I = 2.55 (L2 S4 E3 Q1)*  

Nechť (X, ρ) je metrický prostor, x ∈ X, r > 0. B(x, r) = {y ∈ X : ρ(x, y) < r} je otevřená koule se středem x a poloměrem r.  
x je vnitřním bodem A ⊆ X, pokud existuje r > 0 takové, že B(x, r) ⊆ A.  
A je otevřená, pokud každý bod x ∈ A je jejím vnitřním bodem.  
Vnitřek Int A je množina všech vnitřních bodů A.

<a id="k3-03"></a>
### k3-03 · Věta · Věta 1 (vlastnosti otevřených množin)
*I = 2.55 (L2 S4 E3 Q1)*  

Nechť (X, ρ) je metrický prostor. Pak  
(i) ∅, X jsou otevřené v (X, ρ),  
(ii) sjednocení libovolného systému otevřených množin je otevřená množina,  
(iii) průnik konečně mnoha otevřených množin je otevřená množina.

<a id="k3-04"></a>
### k3-04 · Definice · Konvergence v metrickém prostoru, podposloupnost
*I = 3.0 (L2 S5 E3 Q2)*  

Posloupnost {xₙ} prvků z X konverguje k x ∈ X v (X, ρ), pokud limₙ→∞ ρ(xₙ, x) = 0; x je limitou {xₙ}.  
Je-li {nₖ} rostoucí posloupnost přirozených čísel, je {x_{nₖ}} podposloupnost (vybraná posloupnost) {xₙ}.  
Věta 2: {xₙ} má nejvýše jednu limitu; je-li x limitou {xₙ}, je x také limitou každé vybrané posloupnosti.  
Pozn.: konvergence v (C([0,1]), ρ_sup) splývá se stejnoměrnou konvergencí.

<a id="k3-05"></a>
### k3-05 · Definice · Uzavřená množina
*I = 2.8 (L2 S5 E3 Q1)*  

Nechť (X, ρ) je metrický prostor, A ⊆ X. A je uzavřená v (X, ρ), pokud platí:  
{xₙ} ⊆ A, xₙ → x v (X, ρ) pro nějaké x ∈ X ⇒ x ∈ A.

<a id="k3-06"></a>
### k3-06 · Věta · Věty 3 a 4 (uzavřené vs. otevřené, vlastnosti uzavřených)
*I = 2.55 (L2 S4 E3 Q1)*  

Věta 3: A je otevřená právě tehdy, když X \ A je uzavřená.  
Věta 4: (i) ∅, X jsou uzavřené, (ii) sjednocení konečně mnoha uzavřených množin je uzavřená množina, (iii) průnik libovolného systému uzavřených množin je uzavřená množina.

<a id="k3-07"></a>
### k3-07 · Definice · Uzávěr množiny a Věta 5
*I = 2.55 (L2 S4 E3 Q1)*  

Uzávěr Ā množiny A v (X, ρ) je množina všech limit posloupností z A.  
Věta 5: (i) ∅̄ = ∅, X̄ = X; (ii) A ⊆ B ⇒ Ā ⊆ B̄, speciálně A ⊆ Ā; (iii) (A ∪ B)‾ = Ā ∪ B̄; (iv) Ā je nejmenší uzavřená množina obsahující A.

<a id="k3-08"></a>
### k3-08 · Definice · Hustá množina
*I = 3.5 (L3 S5 E3 Q3)*  

A ⊆ X je hustá v (X, ρ), pokud Ā = X.  
Příklady: ℚ je hustá v ℝ; množina všech polynomů na [a, b] je hustá v (C([a, b]), ρ_sup).

<a id="k3-09"></a>
### k3-09 · Definice · Spojité zobrazení mezi metrickými prostory
*I = 3.0 (L2 S5 E3 Q2)*  

Nechť (X, ρ), (Y, σ) jsou metrické prostory, f: X → Y. f je spojité, jestliže  
∀x ∈ X ∀ε > 0 ∃δ > 0: je-li y ∈ X, ρ(x, y) < δ, pak σ(f(x), f(y)) < ε.

<a id="k3-10"></a>
### k3-10 · Věta · Věta 6 (charakterizace spojitosti)
*I = 3.55 (L3 S5 E4 Q2)*  

Nechť (X, ρ), (Y, σ) jsou metrické prostory, f: X → Y. Následující tvrzení jsou ekvivalentní:  
(i) f je spojité;  
(ii) pro každou otevřenou G v (Y, σ) je f⁻¹(G) otevřená v (X, ρ);  
(iii) pro každou uzavřenou F v (Y, σ) je f⁻¹(F) uzavřená v (X, ρ);  
(iv) pro každou posloupnost xₙ → x v (X, ρ) platí f(xₙ) → f(x) v (Y, σ).

<a id="k3-11"></a>
### k3-11 · Definice · Kompaktní metrický prostor
*I = 3.55 (L3 S5 E4 Q2)*  

(X, ρ) je kompaktní, pokud z každé posloupnosti prvků z X lze vybrat konvergentní podposloupnost.  
K ⊆ X je kompaktní v X, jestliže (K, ρ) je kompaktní, tj. z každé posloupnosti v K lze vybrat podposloupnost konvergentní v X s limitou v K.  
Příklad: [a, b] je kompaktní v ℝ.

<a id="k3-12"></a>
### k3-12 · Věta · Věta 7 (vlastnosti kompaktních prostorů)
*I = 3.55 (L3 S5 E4 Q2)*  

Nechť (X, ρ) je metrický prostor, K ⊆ X.  
(i) Je-li K kompaktní, pak je K uzavřená.  
(ii) Je-li (X, ρ) kompaktní a K uzavřená, pak K je kompaktní.  
(iii) Je-li (X, ρ) kompaktní, (Y, σ) metrický prostor a f: X → Y spojité, pak f(X) je kompaktní v (Y, σ).

<a id="k3-13"></a>
### k3-13 · Věta · Věta 8 (kompaktnost v ℝⁿ)
*I = 3.55 (L3 S5 E4 Q2)*  

K ⊆ ℝⁿ je kompaktní v (ℝⁿ, ρ_eukl) právě tehdy, když je uzavřená a omezená.  
(A je omezená, pokud diam A = sup{ρ(x, y) : x, y ∈ A} < ∞.)

<a id="k3-14"></a>
### k3-14 · Co se pokazí? · Uzavřená a omezená, ale ne kompaktní
*I = 3.85 (L4 S5 E4 Q2)*  
**Otázka:** Ve ℝⁿ platí: uzavřená + omezená ⇔ kompaktní. Najdi protipříklad v (C([0,1]), ρ_sup).  

A = {f ∈ C([0, 1]) : |f(x)| ≤ 1} je uzavřená a omezená v (C([0, 1]), ρ_sup), ale není kompaktní.  
Intuice: v nekonečné dimenzi má jednotková koule „příliš mnoho směrů“ (např. fₙ(x) = xⁿ nemá stejnoměrně konvergentní podposloupnost, bodová limita je nespojitá). Věta 8 je specifická pro konečnou dimenzi.

<a id="k3-15"></a>
### k3-15 · Definice · Cauchyovská posloupnost (Bolzanova–Cauchyova podmínka)
*I = 3.55 (L3 S5 E4 Q2)*  

{xₙ} v (X, ρ) je cauchyovská, pokud  
∀ε > 0 ∃n₀ ∈ ℕ ∀m, n ≥ n₀: ρ(xₘ, xₙ) < ε.  
Věta 9: každá konvergentní posloupnost je cauchyovská.

<a id="k3-16"></a>
### k3-16 · Definice · Úplný metrický prostor
*I = 4.05 (L4 S5 E4 Q3)*  

(X, ρ) je úplný, pokud každá cauchyovská posloupnost prvků z X je konvergentní.  
Příklady: (ℝ, ρ_eukl) a (ℝⁿ, ρ_eukl) jsou úplné; ((0, 1), ρ_eukl) není úplný.

<a id="k3-17"></a>
### k3-17 · Věta · Věta 10 (úplnost a uzavřenost)
*I = 2.85 (L3 S4 E3 Q1)*  

Nechť (X, ρ) je úplný metrický prostor, M ⊆ X. Pak (M, ρ) je úplný právě tehdy, když M je uzavřená v (X, ρ).  
Příklad: M ⊆ ℝⁿ: (M, ρ_eukl) je úplný ⇔ M je uzavřená.

<a id="k3-18"></a>
### k3-18 · Pravda / nepravda · Úplnost (0, 1)
*I = 2.55 (L2 S4 E3 Q1)*  
**Otázka:** ((0, 1), |·|) je úplný metrický prostor.  
**Odpověď:** Nepravda  

Není: xₙ = 1/n je cauchyovská, ale její limita 0 ∉ (0, 1). Souhlasí s Větou 10: (0, 1) není uzavřená v úplném ℝ.

<a id="k3-19"></a>
### k3-19 · Definice · Měřitelná komplexní funkce a Věta 11
*I = 2.3 (L2 S3 E3 Q1)*  

f: X → ℂ na měřitelném prostoru (X, 𝒜) je měřitelná, pokud f⁻¹(V) ∈ 𝒜 pro každou otevřenou V ⊆ ℂ.  
Věta 11: (i) u, v reálné měřitelné, f = u + iv ⇒ f měřitelná; (ii) f = u + iv měřitelná ⇒ u, v, |f| měřitelné; (iii) f, g měřitelné ⇒ f + g, fg měřitelné; (iv) f měřitelná ⇒ existuje měřitelná α, |α| = 1, f = α|f|.

<a id="k3-20"></a>
### k3-20 · Definice · L¹(X, μ) a integrál komplexní funkce
*I = 2.3 (L2 S3 E3 Q1)*  

L¹(X, μ) je soubor všech komplexních měřitelných f na X splňujících ∫_X |f| dμ < ∞.  
Pro E ∈ 𝒜, f = u + iv ∈ L¹(X, μ): ∫_E f dμ = ∫_E u dμ + i ∫_E v dμ.  
Dobře definováno, neboť |u| ≤ |f|, |v| ≤ |f|.

<a id="k3-21"></a>
### k3-21 · Věta · Věta 12 (Jensenova nerovnost)
*I = 4.2 (L4 S4 E4 Q5)*  

Nechť (Ω, 𝒜, μ) je prostor s mírou, μ(Ω) = 1, (a, b) ⊆ ℝ. Je-li f ∈ L¹(Ω, μ) reálná, a < f(x) < b pro x ∈ Ω, a φ konvexní na (a, b), pak  
φ(∫_Ω f dμ) ≤ ∫_Ω φ ∘ f dμ.  
(Konvexní funkce na (a, b) je na (a, b) spojitá.)

<a id="k3-22"></a>
### k3-22 · Most · Jensen → AG nerovnost
*I = 3.2 (L3 S3 E3 Q4)*  
**Otázka:** Jak z Jensenovy nerovnosti plyne (y₁⋯yₙ)^{1/n} ≤ (y₁ + ⋯ + yₙ)/n?  

Vezmi Ω = {1, …, n} s mírou 1/n v každém bodě, f(i) = log yᵢ a φ = exp (konvexní). Jensen: exp((1/n)Σ log yᵢ) ≤ (1/n)Σ yᵢ, tj. geometrický průměr ≤ aritmetický.  
Ve financích: E[φ(X)] ≥ φ(E X) pro konvexní φ – proto má konvexní výplata (opce) hodnotu i při E X fixním.

<a id="k3-23"></a>
### k3-23 · Definice · Sdružené exponenty
*I = 2.75 (L2 S4 E3 Q2)*  

p, q > 0 splňující p + q = pq, neboli 1/p + 1/q = 1, nazýváme sdružené exponenty; pak nutně 1 < p, q < ∞; pro p → 1+ je q → ∞. Dvojici 1, ∞ též nazýváme sdruženými exponenty. Značíme p′ = q.  
Příklady: 2′ = 2, 1′ = ∞, ∞′ = 1, 3′ = 3/2.  
(Oprava: ve skriptu je překlep „1/p + 1/q + 1“.)

<a id="k3-24"></a>
### k3-24 · Věta · Věta 13 (Hölderova a Minkowského nerovnost)
*I = 4.25 (L4 S5 E4 Q4)*  

Nechť p, q jsou sdružené exponenty, 1 < p < ∞, (X, 𝒜, μ) prostor s mírou, f, g: X → [0, ∞] měřitelné. Pak  
(i) Hölder: ∫_X fg dμ ≤ (∫_X fᵖ dμ)^{1/p} (∫_X g^q dμ)^{1/q},  
(ii) Minkowski: (∫_X (f + g)ᵖ dμ)^{1/p} ≤ (∫_X fᵖ dμ)^{1/p} + (∫_X gᵖ dμ)^{1/p}.

<a id="k3-25"></a>
### k3-25 · Definice · Lᵖ-norma a prostor Lᵖ(X, μ), 1 ≤ p < ∞
*I = 4.05 (L4 S5 E4 Q3)*  

Pro měřitelnou f: X → ℂ: ‖f‖ₚ = (∫_X |f|ᵖ dμ)^{1/p}; Lᵖ(X, μ) je množina f s ‖f‖ₚ < ∞.  
Pro podmnožinu ℝⁿ s Lebesgueovou mírou píšeme Lᵖ(X); pro počítací míru na A píšeme ℓᵖ(A), resp. ℓᵖ pro A = ℕ, kde ‖{aₙ}‖ₚ = (Σ |aₙ|ᵖ)^{1/p}.

<a id="k3-26"></a>
### k3-26 · Definice · Esenciální supremum, L^∞
*I = 3.05 (L3 S4 E3 Q2)*  

Pro měřitelnou g: X → [0, ∞] nechť S je množina α ∈ ℝ s μ(g⁻¹((α, ∞])) = 0. Je-li S = ∅, β = ∞, jinak β = inf S. β = ess sup g.  
‖f‖_∞ = ess sup |f|; L^∞(X, μ) = {f : ‖f‖_∞ < ∞} (esenciálně omezené funkce).  
|f(x)| ≤ λ pro s.v. x ⇔ λ ≥ ‖f‖_∞. Pro počítací míru je ess sup = sup.

<a id="k3-27"></a>
### k3-27 · Věta · Věta 14 (Hölderova nerovnost pro Lᵖ)
*I = 4.25 (L4 S5 E4 Q4)*  

Nechť p, q jsou sdružené exponenty, 1 ≤ p ≤ ∞, f ∈ Lᵖ(X, μ), g ∈ L^q(X, μ). Pak fg ∈ L¹(X, μ) a  
‖fg‖₁ ≤ ‖f‖ₚ ‖g‖_q.

<a id="k3-28"></a>
### k3-28 · Věta · Věta 15 (trojúhelníková nerovnost pro Lᵖ)
*I = 3.55 (L3 S5 E4 Q2)*  

Nechť 1 ≤ p ≤ ∞, f, g ∈ Lᵖ(X, μ). Pak f + g ∈ Lᵖ(X, μ) a  
‖f + g‖ₚ ≤ ‖f‖ₚ + ‖g‖ₚ.  
(Oprava: ve skriptu překlep ‖g‖_q.)

<a id="k3-29"></a>
### k3-29 · Co se pokazí? · Proč třídy ekvivalence v Lᵖ?
*I = 2.85 (L3 S4 E3 Q1)*  
**Otázka:** ρ(f, g) = ‖f − g‖ₚ na Lᵖ(X, μ) – proč to není metrika na funkcích a jak se to opraví?  

‖f − g‖ₚ = 0 neimplikuje f = g, jen f = g μ-s.v. – selže axiom (i) metriky.  
Řešení: f ∼ g ⇔ f = g μ-s.v.; na třídách ekvivalence je ρ(F, G) = ‖f − g‖ₚ (f ∈ F, g ∈ G) korektně definovaná metrika. Lᵖ(X, μ) je vektorový prostor nad ℂ.

<a id="k3-30"></a>
### k3-30 · Věta · Věta 16 (úplnost Lᵖ)
*I = 4.8 (L5 S5 E5 Q4)*  

Nechť (X, 𝒜, μ) je prostor s mírou, 1 ≤ p ≤ ∞. Pak Lᵖ(X, μ) je úplný metrický prostor.

<a id="k3-31"></a>
### k3-31 · Věta · Věta 17 (konvergence v Lᵖ a bodová konvergence s.v.)
*I = 3.3 (L3 S4 E4 Q2)*  

Nechť 1 ≤ p ≤ ∞, {fₙ} je cauchyovská posloupnost v Lᵖ(X, μ) s limitou f. Pak existuje podposloupnost {f_{nₖ}} taková, že f_{nₖ}(x) → f(x) pro μ-s.v. x ∈ X.

<a id="k3-32"></a>
### k3-32 · Pravda / nepravda · Lᵖ-konvergence ⇒ bodová s.v.?
*I = 3.3 (L3 S4 E4 Q2)*  
**Otázka:** {fₙ} cauchyovská v Lᵖ, p < ∞ ⇒ fₙ → f μ-s.v.  
**Odpověď:** Nepravda  

Obecně ne. Věta 17 zaručuje bodovou konvergenci s.v. pouze pro vhodnou podposloupnost.

<a id="k3-33"></a>
### k3-33 · Co se pokazí? · Bodově k 0, ale ne v Lᵖ
*I = 3.05 (L3 S4 E3 Q2)*  
**Otázka:** Najdi fₙ s fₙ(x) → 0 pro každé x ∈ ℝ, ale fₙ ↛ 0 v Lᵖ(ℝ).  

fₙ = χ_(n, n+1): pro každé x je fₙ(x) = 0 od jistého n, ale ‖fₙ‖ₚ = 1 pro všechna n. „Hmota utíká do nekonečna“ – bodová konvergence nekontroluje integrál (srv. předpoklad majoranty v Lebesgueově větě).

<a id="k3-34"></a>
### k3-34 · Definice · Jednoduchá funkce
*I = 2.75 (L2 S4 E3 Q2)*  

s: X → ℂ je jednoduchá, pokud obor hodnot s je konečný. Lze psát s = Σᵢ₌₁ⁿ αᵢ χ_{Aᵢ}, kde {α₁, …, αₙ} je obor hodnot a Aᵢ = {x : s(x) = αᵢ}; s je měřitelná ⇔ Aᵢ ∈ 𝒜 pro všechna i.

<a id="k3-35"></a>
### k3-35 · Věta · Věta 18 (aproximace jednoduchými funkcemi)
*I = 3.55 (L3 S5 E4 Q2)*  

Nechť (X, 𝒜) je měřitelný prostor, f: X → [0, ∞] měřitelná. Pak existují jednoduché měřitelné sₙ takové, že  
(a) 0 ≤ s₁ ≤ s₂ ≤ ⋯ ≤ f,  
(b) limₙ sₙ(x) = f(x) pro x ∈ X.

<a id="k3-36"></a>
### k3-36 · Věta · Věta 19 (hustota jednoduchých funkcí v Lᵖ)
*I = 3.3 (L3 S4 E4 Q2)*  

Nechť S je množina všech komplexních měřitelných jednoduchých s na X splňujících μ({x : s(x) ≠ 0}) < ∞. Je-li 1 ≤ p < ∞, pak S je hustá v Lᵖ(X, μ).

<a id="k3-37"></a>
### k3-37 · Definice · Nosič, C_c(X), C₀(ℝⁿ)
*I = 2.3 (L2 S3 E3 Q1)*  

supp f = uzávěr {x ∈ X : f(x) ≠ 0}. C_c(X) = spojité komplexní funkce s kompaktním nosičem (vektorový prostor; je-li X kompaktní, C_c(X) = C(X)).  
f: ℝⁿ → ℂ se anuluje v ∞, pokud ∀ε > 0 ∃ kompaktní K: |f(x)| < ε pro x ∈ ℝⁿ \ K; spojité takové funkce tvoří C₀(ℝⁿ).  
Příklad: 1/(1 + |x|) ∈ C₀(ℝⁿ) \ C_c(ℝⁿ).

<a id="k3-38"></a>
### k3-38 · Věta · Věta 20 (Luzinova)
*I = 2.85 (L3 S3 E4 Q1)*  

Nechť f: ℝⁿ → ℂ je lebesgueovsky měřitelná a λⁿ({x : f(x) ≠ 0}) < ∞. Nechť ε > 0. Pak existuje g ∈ C_c(ℝⁿ) splňující λⁿ({x : f(x) ≠ g(x)}) < ε a sup |g| ≤ sup |f|.

<a id="k3-39"></a>
### k3-39 · Věta · Věta 21 (hustota spojitých funkcí v Lᵖ)
*I = 3.3 (L3 S4 E4 Q2)*  

Nechť 1 ≤ p < ∞. Pak C_c(ℝⁿ) je hustá v Lᵖ(ℝⁿ).

<a id="k3-40"></a>
### k3-40 · Pravda / nepravda · C_c hustá v L^∞?
*I = 2.85 (L3 S4 E3 Q1)*  
**Otázka:** C_c(ℝ) je hustá v L^∞(ℝ).  
**Odpověď:** Nepravda  

Věta 21 vyžaduje p < ∞. Limita v ‖·‖_∞ spojitých funkcí je (s.v. rovna) spojité funkci, takže např. χ_[0,1] nelze aproximovat. Uzávěr C_c v supremové metrice je C₀ (Věta 22).

<a id="k3-41"></a>
### k3-41 · Věta · Věta 22 (uzávěr C_c v supremové metrice)
*I = 2.3 (L2 S3 E3 Q1)*  

Nechť (C(ℝⁿ), ρ_∞) je prostor omezených spojitých funkcí na ℝⁿ se supremovou metrikou ρ_∞(f, g) = sup |f(x) − g(x)|. Pak uzávěr C_c(ℝⁿ) v tomto prostoru je C₀(ℝⁿ).

<a id="k3-42"></a>
### k3-42 · Definice · Prostor se skalárním součinem, norma
*I = 4.05 (L4 S5 E4 Q3)*  

H je vektorový prostor nad ℂ; každé dvojici x, y ∈ H je přiřazeno ⟨x, y⟩ ∈ ℂ tak, že  
(i) ⟨x, y⟩ je komplexně sdružené k ⟨y, x⟩,  
(ii) ⟨x + y, z⟩ = ⟨x, z⟩ + ⟨y, z⟩,  
(iii) ⟨αx, y⟩ = α⟨x, y⟩,  
(iv) ⟨x, x⟩ ≥ 0,  
(v) ⟨x, x⟩ = 0 ⇔ x = 0.  
‖x‖ = √⟨x, x⟩. Platí Schwarzova nerovnost |⟨x, y⟩| ≤ ‖x‖‖y‖ a trojúhelníková ‖x + y‖ ≤ ‖x‖ + ‖y‖; ρ(x, y) = ‖x − y‖ je metrika.

<a id="k3-43"></a>
### k3-43 · Definice · Hilbertův prostor
*I = 4.55 (L5 S5 E4 Q4)*  

Prostor se skalárním součinem H je Hilbertův, je-li metrický prostor (H, ρ), ρ(x, y) = ‖x − y‖, úplný.  
Příklady: ℂ s ⟨x, y⟩ = x·ȳ; ℂⁿ s ⟨x, y⟩ = Σ xᵢ ȳᵢ; L²(X, μ) s ⟨f, g⟩ = ∫_X f ḡ dμ (norma ‖f‖₂).

<a id="k3-44"></a>
### k3-44 · Co se pokazí? · Skalární součin bez úplnosti
*I = 3.05 (L3 S4 E3 Q2)*  
**Otázka:** Proč spojité funkce na [0, 1] s ⟨f, g⟩ = ∫₀¹ f ḡ dt nejsou Hilbertův prostor?  

Je to prostor se skalárním součinem, ale není úplný: cauchyovské posloupnosti spojitých funkcí v L²-normě mohou mít limitu nespojitou (např. aproximace skoku). Jeho zúplněním je L²([0, 1]).

<a id="k3-45"></a>
### k3-45 · Věta · Věta 23 (spojitost skalárního součinu a normy)
*I = 2.55 (L2 S4 E3 Q1)*  

Nechť H je Hilbertův prostor, y ∈ H. Pak zobrazení x ↦ ⟨x, y⟩, x ↦ ⟨y, x⟩, x ↦ ‖x‖ jsou spojitá na H.

<a id="k3-46"></a>
### k3-46 · Definice · Uzavřený podprostor, konvexní množina
*I = 2.55 (L2 S4 E3 Q1)*  

M ⊆ H je podprostor, pokud x, y ∈ M ⇒ x + y ∈ M a x ∈ M, α ∈ ℂ ⇒ αx ∈ M. Je uzavřený, je-li uzavřenou podmnožinou H. Je-li M podprostor, je M̄ také podprostor.  
E ⊆ V je konvexní, pokud x, y ∈ E, 0 < t < 1 ⇒ (1 − t)x + ty ∈ E.

<a id="k3-47"></a>
### k3-47 · Definice · Ortogonalita, x^⊥, M^⊥
*I = 3.75 (L3 S5 E4 Q3)*  

x ⊥ y, pokud ⟨x, y⟩ = 0 (relace je symetrická).  
x^⊥ = {y ∈ H : ⟨x, y⟩ = 0}, M^⊥ = {y ∈ H : ⟨x, y⟩ = 0 pro každé x ∈ M}.  
x^⊥ a M^⊥ jsou uzavřené podprostory H.  
Příklad: H = L²((0, 1)), g ≡ 1 ⇒ g^⊥ = {f : ∫₀¹ f = 0}.

<a id="k3-48"></a>
### k3-48 · Věta · Věta 24 (prvek s nejmenší normou)
*I = 4.05 (L4 S5 E4 Q3)*  

Nechť H je Hilbertův prostor, E ⊆ H neprázdná, uzavřená a konvexní. Pak existuje právě jeden x ∈ E takový, že ‖x‖ = min_{y∈E} ‖y‖.  
(V důkazu klíčové rovnoběžníkové pravidlo ‖x + y‖² + ‖x − y‖² = 2‖x‖² + 2‖y‖².)

<a id="k3-49"></a>
### k3-49 · Co se pokazí? · Věta 24 bez uzavřenosti / konvexity
*I = 3.3 (L3 S4 E4 Q2)*  
**Otázka:** Co se pokazí ve Větě 24, vynecháme-li uzavřenost, resp. konvexitu E?  

Bez uzavřenosti: E = {y : ‖y − a‖ < 1}, ‖a‖ = 2 – inf ‖y‖ = 1 se nenabývá (existence selže).  
Bez konvexity: E = jednotková sféra {‖y‖ = 1} – minimum nabývá každý bod (jednoznačnost selže).  
Úplnost H je nutná také: minimalizující posloupnost je cauchyovská díky rovnoběžníkovému pravidlu, limitu potřebujeme v E.

<a id="k3-50"></a>
### k3-50 · Věta · Věta 25 (o ortogonální projekci)
*I = 5.0 (L5 S5 E5 Q5)*  

Nechť H je Hilbertův prostor a M jeho uzavřený podprostor.  
(i) Pro každé x ∈ H existuje jednoznačný rozklad x = Px + Qx, kde Px ∈ M a Qx ∈ M^⊥.  
(ii) Px, Qx jsou body z M, resp. M^⊥, které mají od x nejmenší vzdálenost.  
(iii) P: H → M, Q: H → M^⊥ jsou lineární.  
(iv) ‖x‖² = ‖Px‖² + ‖Qx‖².

<a id="k3-51"></a>
### k3-51 · Věta · Věta 26 (Rieszova věta o reprezentaci, Hilbertův prostor)
*I = 4.8 (L5 S5 E5 Q4)*  

Nechť H je Hilbertův prostor a L je spojitý lineární funkcionál na H. Pak existuje právě jedno y ∈ H takové, že Lx = ⟨x, y⟩ pro x ∈ H.

<a id="k3-52"></a>
### k3-52 · Definice · Ortonormální množina, Fourierovy koeficienty
*I = 3.5 (L3 S5 E3 Q3)*  

{u_α : α ∈ A} je ortonormální, pokud ⟨u_α, u_β⟩ = 0 pro α ≠ β a ‖u_α‖ = 1 pro všechna α.  
Pro x ∈ H je x̂(α) = ⟨x, u_α⟩, α ∈ A – Fourierovy koeficienty x vzhledem k {u_α}.

<a id="k3-53"></a>
### k3-53 · Věta · Věta 27 (konečné ortonormální množiny)
*I = 4.25 (L4 S5 E4 Q4)*  

Nechť {u_α : α ∈ F} je konečná ortonormální množina v H, M_F její lineární obal.  
(i) Je-li φ komplexní funkce na F, existuje y ∈ M_F s ŷ(α) = φ(α); y = Σ_{α∈F} φ(α)u_α a ‖y‖² = Σ |φ(α)|².  
(ii) Je-li x ∈ H a s_F(x) = Σ_{α∈F} x̂(α)u_α, pak ‖x − s_F(x)‖ < ‖x − s‖ pro s ∈ M_F, s ≠ s_F(x), a Σ_{α∈F} |x̂(α)|² ≤ ‖x‖². Tj. s_F(x) je nejlepší aproximace x v M_F.

<a id="k3-54"></a>
### k3-54 · Definice · Součet přes libovolnou množinu, izometrie
*I = 2.3 (L2 S3 E3 Q1)*  

Σ_{α∈A} φ(α) je Lebesgueův integrál φ vzhledem k počítací míře na A; pro 0 ≤ φ ≤ ∞ je to supremum všech konečných součtů φ(α₁) + ⋯ + φ(αₙ) přes po dvou různé αᵢ.  
f: (X, ρ) → (Y, σ) je izometrie, pokud σ(f(x), f(y)) = ρ(x, y) pro x, y ∈ X.

<a id="k3-55"></a>
### k3-55 · Věta · Věta 28 (Bessel, Riesz–Fischer)
*I = 4.05 (L4 S5 E4 Q3)*  

Nechť {u_α : α ∈ A} je ortonormální množina v H a P její lineární obal.  
(i) Besselova nerovnost: Σ_{α∈A} |x̂(α)|² ≤ ‖x‖², x ∈ H.  
(ii) Rieszova–Fischerova věta: x ↦ x̂ je spojité lineární zobrazení H na ℓ²(A).  
(iii) Restrikce tohoto zobrazení na P je izometrie P na ℓ²(A).

<a id="k3-56"></a>
### k3-56 · Věta · Věta 29 (maximální ortonormální množina, Parseval)
*I = 4.8 (L5 S5 E5 Q4)*  

Pro ortonormální množinu {u_α : α ∈ A} v H jsou ekvivalentní:  
(i) {u_α} je maximální (každá ortonormální množina obsahující {u_α} je rovna {u_α});  
(ii) lineární obal {u_α} je hustý v H;  
(iii) Σ_{α∈A} |x̂(α)|² = ‖x‖² pro x ∈ H;  
(iv) Parsevalova rovnost: Σ_{α∈A} x̂(α) ŷ(α)‾ = ⟨x, y⟩ pro x, y ∈ H.  
Maximální ortonormální množina = ortonormální báze H.

<a id="k3-57"></a>
### k3-57 · Věta · Věta 30 a izomorfismus s ℓ²(A)
*I = 3.6 (L4 S4 E4 Q2)*  

Hilbertovy prostory H₁, H₂ jsou izomorfní, existuje-li lineární bijekce Λ: H₁ → H₂ s ⟨Λx, Λy⟩ = ⟨x, y⟩.  
Věta 30: každá ortonormální množina B v H je obsažena v nějaké maximální ortonormální množině A.  
Důsledek: je-li {u_α : α ∈ A} maximální ortonormální, je x ↦ x̂ izomorfismus H na ℓ²(A); každý netriviální Hilbertův prostor je izomorfní ℓ²(A) pro nějakou A.

<a id="k3-58"></a>
### k3-58 · Definice · Částečné uspořádání, Hausdorffova věta o maximalitě
*I = 2.3 (L2 S3 E3 Q1)*  

(P, ≤) je částečně uspořádaná: (i) a ≤ b, b ≤ c ⇒ a ≤ c, (ii) a ≤ a, (iii) a ≤ b, b ≤ a ⇒ a = b. L ⊆ P je totálně uspořádaná, pokud pro všechna a, b ∈ L je a ≤ b nebo b ≤ a.  
Hausdorffova věta o maximalitě: každá neprázdná částečně uspořádaná množina obsahuje maximální totálně uspořádanou podmnožinu. (Používá se v důkazu Věty 30.)

<a id="k3-59"></a>
### k3-59 · Definice · Trigonometrické polynomy a báze L²(𝕋)
*I = 3.25 (L3 S4 E3 Q3)*  

𝕋 = {z ∈ ℂ : |z| = 1}; funkce na 𝕋 ztotožňujeme s 2π-periodickými funkcemi na ℝ (f(t) = F(e^{it})). Lᵖ(𝕋) bereme vůči normované míře dx/2π na (−π, π).  
Trigonometrický polynom: f(t) = a₀ + Σ_{n=1}^N (aₙ cos nt + bₙ sin nt) = Σ_{n=−N}^N cₙ e^{int}.  
uₙ(t) = e^{int}, n ∈ ℤ, je maximální ortonormální množina v L²(𝕋) se ⟨f, g⟩ = (1/2π)∫_{−π}^{π} f ḡ dt.

<a id="k3-60"></a>
### k3-60 · Definice · Fourierovy koeficienty a Fourierova řada na 𝕋
*I = 4.25 (L4 S5 E4 Q4)*  

Pro f ∈ L¹(𝕋): f̂(n) = (1/2π) ∫_{−π}^{π} f(t) e^{−int} dt, n ∈ ℤ.  
Fourierova řada: Σ_{n=−∞}^{∞} f̂(n) e^{int}; částečné součty s_N(t) = Σ_{n=−N}^{N} f̂(n) e^{int}.

<a id="k3-61"></a>
### k3-61 · Věta · Riesz–Fischer a Parseval na 𝕋
*I = 3.8 (L4 S4 E4 Q3)*  

Riesz–Fischer: je-li Σ_{n∈ℤ} |cₙ|² < ∞, existuje f ∈ L²(𝕋) s cₙ = f̂(n) pro n ∈ ℤ.  
Parseval: pro f, g ∈ L²(𝕋) je Σ f̂(n) ĝ(n)‾ = (1/2π)∫_{−π}^{π} f ḡ dt; speciálně Σ |f̂(n)|² = (1/2π)∫ |f|².  
Důsledky: ‖f − s_N‖₂ → 0 (částečné součty konvergují v L²); f ↦ f̂ je izomorfismus L²(𝕋) a ℓ²(ℤ).

<a id="k3-62"></a>
### k3-62 · Definice · Reálná Fourierova řada, sudé a liché funkce
*I = 2.75 (L2 S3 E4 Q2)*  

Pro reálnou f ∈ L¹(𝕋): a₀/2 + Σ (aₙ cos nt + bₙ sin nt), kde  
a₀ = (1/π)∫_{−π}^{π} f, aₙ = (1/π)∫ f(t) cos nt dt, bₙ = (1/π)∫ f(t) sin nt dt.  
Parseval: (1/π)∫ |f|² = a₀²/2 + Σ (aₙ² + bₙ²).  
f sudá ⇒ bₙ = 0, aₙ = (2/π)∫₀^π f cos nt; f lichá ⇒ aₙ = 0, bₙ = (2/π)∫₀^π f sin nt.

<a id="k3-63"></a>
### k3-63 · Most · Parseval počítá řady
*I = 3.05 (L3 S3 E4 Q2)*  
**Otázka:** Jak z Fourierovy řady funkce sgn t na [−π, π) plyne Σ_{k≥0} 1/(2k+1)² = π²/8?  

sgn t má reálnou Fourierovu řadu (4/π) Σ_{k≥0} sin((2k+1)t)/(2k+1). Parseval: (1/π)∫_{−π}^{π} 1 dt = 2 = (16/π²) Σ 1/(2k+1)², odtud Σ 1/(2k+1)² = π²/8.  
Pro f(t) = t²: řada π²/3 + 4Σ (−1)ⁿ cos(nt)/n²; kdybychom věděli, že v t = π konverguje k f, dostaneme Σ 1/n² = π²/6.

<a id="k3-64"></a>
### k3-64 · Definice · Normovaný lineární prostor, Banachův prostor
*I = 4.05 (L4 S5 E4 Q3)*  

X vektorový prostor nad ℂ, každému x přiřazeno ‖x‖ ≥ 0 tak, že (i) ‖x + y‖ ≤ ‖x‖ + ‖y‖, (ii) ‖αx‖ = |α|‖x‖, (iii) ‖x‖ = 0 ⇒ x = 0.  
ρ(x, y) = ‖x − y‖ je metrika. Banachův prostor = normovaný lineární prostor úplný v této metrice.  
Příklady: ℂ; každý Hilbertův prostor; Lᵖ(X, μ), 1 ≤ p ≤ ∞.  
(Oprava: ve skriptu překlep „‖x‖ = 0 ⇒ ‖x‖ = 0“.)

<a id="k3-65"></a>
### k3-65 · Co se pokazí? · Normovaný, ale ne Banachův
*I = 2.85 (L3 S4 E3 Q1)*  
**Otázka:** Uveď normovaný lineární prostor, který není Banachův.  

X = {{aₙ} : aₙ ≠ 0 jen pro konečně mnoho n} se ‖{aₙ}‖ = supₙ |aₙ|. Posloupnost x^(k) = (1, 1/2, …, 1/k, 0, 0, …) je cauchyovská, ale její „limita“ (1/n)ₙ v X neleží.

<a id="k3-66"></a>
### k3-66 · Definice · Norma lineárního zobrazení, omezený funkcionál
*I = 3.55 (L3 S5 E4 Q2)*  

Pro lineární Λ: X → Y: ‖Λ‖ = sup{‖Λx‖_Y : ‖x‖_X ≤ 1} (stačí sup přes ‖x‖ = 1). Je-li ‖Λ‖ < ∞, je Λ omezené; pro Y = ℂ omezený lineární funkcionál.  
‖Λ‖ je nejmenší číslo s ‖Λx‖ ≤ ‖Λ‖‖x‖ pro všechna x.  
Příklad: φ: ℓ¹ → ℂ, φ({xₙ}) = x₁, má ‖φ‖ = 1 a normy nabývá.

<a id="k3-67"></a>
### k3-67 · Věta · Věta 31 (omezenost ⇔ spojitost)
*I = 3.85 (L4 S5 E4 Q2)*  

Nechť X, Y jsou normované lineární prostory, Λ: X → Y lineární. Ekvivalentní:  
(i) Λ je omezené; (ii) Λ je spojité; (iii) Λ je spojité v 0.

<a id="k3-68"></a>
### k3-68 · Věta · Věta 32 (Baireova)
*I = 4.15 (L5 S5 E4 Q2)*  

Nechť (X, ρ) je úplný metrický prostor. Pak průnik spočetně mnoha hustých otevřených množin v X je hustá množina v X (speciálně neprázdná, je-li X ≠ ∅).  
A je typu G_δ, je-li průnikem spočetně mnoha otevřených množin (např. {0} v ℝ).

<a id="k3-69"></a>
### k3-69 · Věta · Věta 33 (Banach–Steinhaus, princip stejnoměrné omezenosti)
*I = 4.15 (L5 S4 E5 Q2)*  

Nechť X je Banachův prostor, Y normovaný lineární prostor, {Λ_α}_{α∈A} omezená lineární zobrazení X do Y. Pak buď  
(i) existuje M < ∞ s ‖Λ_α‖ ≤ M pro všechna α ∈ A,  
nebo  
(ii) sup_α ‖Λ_α x‖ = ∞ pro všechna x z nějaké husté G_δ množiny v X.

<a id="k3-70"></a>
### k3-70 · Most · Divergentní Fourierova řada spojité funkce
*I = 3.05 (L3 S3 E4 Q2)*  
**Otázka:** Jak z Banach–Steinhausovy věty plyne existence f ∈ C(𝕋), jejíž Fourierova řada diverguje v 0?  

Λₙf = sₙ(f, 0) (částečný součet v 0) jsou omezené funkcionály na Banachově C(𝕋) a ‖Λₙ‖ → ∞. Alternativa (i) Věty 33 tedy neplatí, takže sup_n |sₙ(f, 0)| = ∞ pro f z husté G_δ množiny – takové f existují (dokonce „většina“).

<a id="k3-71"></a>
### k3-71 · Věta · Věta 34 (o otevřeném zobrazení, Banachovy prostory)
*I = 3.85 (L4 S4 E5 Q2)*  

Nechť X, Y jsou Banachovy prostory a Λ omezené lineární zobrazení X na Y. Pak Λ(G) je otevřená v Y pro každou otevřenou G v X.

<a id="k3-72"></a>
### k3-72 · Věta · Věta 35 (spojitost inverzního zobrazení)
*I = 3.3 (L3 S4 E4 Q2)*  

Nechť X, Y jsou Banachovy prostory, Λ omezené lineární zobrazení X na Y, které je prosté. Pak existuje δ > 0 s ‖Λx‖ ≥ δ‖x‖ pro x ∈ X; tedy Λ⁻¹ je omezené lineární zobrazení Y na X.

<a id="k3-73"></a>
### k3-73 · Věta · Věta 36 (Hahnova–Banachova)
*I = 4.6 (L5 S5 E5 Q3)*  

Je-li M podprostor normovaného lineárního prostoru X a f omezený lineární funkcionál na M, pak f lze rozšířit na omezený lineární funkcionál F na X s ‖F‖ = ‖f‖.  
(Pro Hilbertův X je rozšíření jediné a je rovno 0 na M^⊥; obecně jich může existovat více.)

<a id="k3-74"></a>
### k3-74 · Věta · Věty 37 a 38 (důsledky Hahn–Banacha)
*I = 3.3 (L3 S4 E4 Q2)*  

Věta 37: Nechť M je uzavřený podprostor normovaného X a x₀ ∈ X \ M. Pak existuje omezený lineární funkcionál f na X s f(x) = 0 pro x ∈ M a f(x₀) ≠ 0.  
Věta 38: Je-li x₀ ∈ X, x₀ ≠ 0, existuje omezený lineární funkcionál f na X s normou 1 a f(x₀) = ‖x₀‖.

<a id="k3-75"></a>
### k3-75 · Definice · Duální prostor X*
*I = 4.05 (L4 S5 E4 Q3)*  

X* = soubor všech omezených lineárních funkcionálů na normovaném X.  
• X* je Banachův prostor.  
• X ≠ {0} ⇒ X* ≠ {0}; X* odděluje body X.  
• ‖x‖ = sup{|f(x)| : f ∈ X*, ‖f‖ = 1}; f ↦ f(x) je omezený funkcionál na X* s normou ‖x‖.

<a id="k3-76"></a>
### k3-76 · Věta · Věta 39 (duál Lᵖ)
*I = 4.25 (L4 S4 E5 Q4)*  

Nechť (X, 𝒜, μ) je prostor se σ-konečnou mírou, 1 ≤ p < ∞, Φ omezený lineární funkcionál na Lᵖ(X, μ). Pak existuje právě jedna g ∈ L^q(X, μ), q sdružený exponent k p, taková, že  
Φ(f) = ∫_X f g dμ, f ∈ Lᵖ(X, μ), a ‖Φ‖ = ‖g‖_q.  
Tj. g ↦ Φ je lineární izometrie L^q na (Lᵖ)*.

<a id="k3-77"></a>
### k3-77 · Pravda / nepravda · Duál L^∞
*I = 3.3 (L3 S4 E4 Q2)*  
**Otázka:** (L^∞[0, 1])* = L¹[0, 1] jako ve Větě 39.  
**Odpověď:** Nepravda  

Věta 39 neplatí pro p = ∞: existuje omezený lineární funkcionál na L^∞([0, 1]), který není tvaru ∫ fg pro g ∈ L¹([0, 1]).

<a id="k3-78"></a>
### k3-78 · Věta · Věta 40 (reprezentace nezáporných funkcionálů na C(K))
*I = 3.8 (L4 S4 E4 Q3)*  

Λ na C(K) je nezáporný, pokud Λf ≥ 0 pro každou nezápornou f ∈ C(K).  
Věta 40: Nechť K je kompaktní metrický prostor, Λ nezáporný lineární funkcionál na C(K). Pak existuje právě jedna regulární borelovská míra μ na K s Λ(f) = ∫_K f dμ, f ∈ C(K).  
Regulární: μ(B) = inf{μ(U) : U ⊇ B otevřená} = sup{μ(F) : F ⊆ B uzavřená}.

<a id="k3-79"></a>
### k3-79 · Definice · Komplexní míra, totální variace
*I = 2.8 (L3 S3 E3 Q2)*  

μ: 𝒜 → ℂ je komplexní míra, pokud μ(∅) = 0 a μ(⋃ Aₙ) = Σ μ(Aₙ) pro po dvou disjunktní Aₙ ∈ 𝒜.  
|μ|(E) = sup Σₙ |μ(Eₙ)| přes všechny rozklady E = ⋃ Eₙ na disjunktní měřitelné množiny; |μ| je nezáporná míra, |μ|(X) < ∞ (totální variace).  
Existuje h, |h| = 1, s dμ = h d|μ|; ∫ f dμ := ∫ f h d|μ|.

<a id="k3-80"></a>
### k3-80 · Věta · Věta 41 (Rieszova věta o reprezentaci duálu C(K))
*I = 3.8 (L4 S4 E4 Q3)*  

Nechť K je kompaktní metrický prostor a Φ omezený lineární funkcionál na C(K). Pak existuje právě jedna regulární komplexní borelovská míra μ splňující Φ(f) = ∫_K f dμ, f ∈ C(K). Navíc ‖Φ‖ = |μ|(K).

<a id="k3-81"></a>
### k3-81 · Definice · Fourierova transformace na L¹(ℝ)
*I = 4.45 (L4 S5 E4 Q5)*  

m = Lebesgueova míra na ℝ dělená √(2π); Lᵖ = Lᵖ(ℝ) s normou vůči m.  
Pro f ∈ L¹: f̂(t) = ∫_{−∞}^{∞} f(x) e^{−ixt} dm(x), t ∈ ℝ.  
Integrál konverguje pro každé t, neboť |f(x)e^{−ixt}| = |f(x)|.

<a id="k3-82"></a>
### k3-82 · Věta · Věta 42 (základní vlastnosti Fourierovy transformace)
*I = 3.5 (L3 S4 E4 Q3)*  

Nechť f ∈ L¹, α, λ ∈ ℝ.  
(i) g(x) = f(x)e^{iαx} ⇒ ĝ(t) = f̂(t − α).  
(ii) g(x) = f(x − α) ⇒ ĝ(t) = f̂(t)e^{−iαt}.  
(iii) g(x) = f(−x)‾ (komplexně sdružené) ⇒ ĝ(t) = f̂(t)‾.  
(iv) g(x) = f(x/λ), λ > 0 ⇒ ĝ(t) = λ f̂(λt).  
(Pozn.: ve skriptu se při převodu ztratily pruhy komplexního sdružení v (iii).)

<a id="k3-83"></a>
### k3-83 · Věta · Věta 43 a definice konvoluce
*I = 4.25 (L4 S5 E4 Q4)*  

Nechť f, g ∈ L¹. Pak ∫ |f(x − y)g(y)| dm(y) < ∞ pro s.v. x ∈ ℝ; pro tato x položme  
h(x) = ∫ f(x − y)g(y) dm(y).  
Pak h ∈ L¹ a ‖h‖₁ ≤ ‖f‖₁‖g‖₁. h = f ∗ g je konvoluce f a g.

<a id="k3-84"></a>
### k3-84 · Věta · Věta 44 (Fourierova transformace konvoluce a derivace)
*I = 4.7 (L4 S5 E5 Q5)*  

Nechť f ∈ L¹.  
(i) g ∈ L¹, h = f ∗ g ⇒ ĥ(t) = f̂(t)ĝ(t).  
(ii) Patří-li g(x) = −ix f(x) do L¹, pak ĝ(t) = (f̂)′(t).  
(iii) Je-li f′ ∈ L¹, pak (f′)^(t) = it f̂(t).  
(Fourierova transformace převádí konvoluci na součin a derivaci na násobení.)

<a id="k3-85"></a>
### k3-85 · Věta · Věta 45 (spojitost Fourierovy transformace)
*I = 4.05 (L4 S4 E5 Q3)*  

Je-li f ∈ L¹, pak f̂ ∈ C₀ a ‖f̂‖_∞ ≤ ‖f‖₁.  
Tvrzení: f(x) = e^{−x²/2} splňuje f̂ = f.

<a id="k3-86"></a>
### k3-86 · Věta · Věta 46 (o inverzi) a jednoznačnost
*I = 4.8 (L5 S5 E5 Q4)*  

Pokud f ∈ L¹, f̂ ∈ L¹ a g(x) = ∫ f̂(t) e^{ixt} dm(t), pak g ∈ C₀ a f(x) = g(x) s.v.  
Důsledek (jednoznačnost): f ∈ L¹ a f̂(t) = 0 pro všechna t ⇒ f = 0 s.v.

<a id="k3-87"></a>
### k3-87 · Definice · Fourierova transformace na L²
*I = 3.8 (L4 S4 E4 Q3)*  

Tvrzení: f ∈ L¹ ∩ L² ⇒ f̂ ∈ L² a ‖f̂‖₂ = ‖f‖₂.  
Pro f ∈ L² je fχ_(−N,N) ∈ L¹ a posloupnost {(fχ_(−N,N))^} je cauchyovská v L²; definujeme f̂ = lim_N (fχ_(−N,N))^ v L².  
Pro f ∈ L² je f̂ prvek L² (definován jen s.v.); pro f ∈ L¹ ∩ L² obě definice splývají s.v.

<a id="k3-88"></a>
### k3-88 · Věta · Věta 47 (Plancherel a Parseval)
*I = 4.55 (L5 S4 E5 Q4)*  

Nechť f, g ∈ L². Pak  
(i) ‖f‖₂ = ‖f̂‖₂ (Plancherelova rovnost);  
(ii) ∫ f(x) g(x)‾ dm(x) = ∫ f̂(t) ĝ(t)‾ dm(t) (Parsevalova rovnost).

<a id="k3-89"></a>
### k3-89 · Most · Diferenciální rovnice přes Fourierovu transformaci
*I = 3.45 (L3 S3 E4 Q4)*  
**Otázka:** Jak Fourierova transformace řeší −u″ + u = f (f, u ∈ L¹)?  

Transformací (Věta 44(iii)): (t² + 1)û(t) = f̂(t), tj. û = f̂/(1 + t²). Protože 1/(1 + t²) je (až na konstantu) transformace e^{−|x|}, je u konvoluce: u(x) = ½ ∫ e^{−|x−y|} f(y) dy.  
Rovnice má nekonečně mnoho řešení, ale toto je jediné v L¹. Stejný princip (derivace → násobení) se používá při oceňování opcí přes charakteristické funkce.

<a id="k3-90"></a>
### k3-90 · Definice · Exponenciála na ℂ
*I = 2.75 (L2 S4 E3 Q2)*  

exp(z) = Σ zⁿ/n! (absolutně konvergentní), e^{a+b} = e^a e^b, Eulerův vzorec e^{x+iy} = e^x(cos y + i sin y).  
e^z ≠ 0; každé w ≠ 0 je tvaru e^z; exp je periodická s periodou 2πi.  
sin z = (e^{iz} − e^{−iz})/(2i), cos z = (e^{iz} + e^{−iz})/2.

<a id="k3-91"></a>
### k3-91 · Definice · Souvislá množina, komponenty, oblast
*I = 2.55 (L2 S4 E3 Q1)*  

E není souvislá, pokud E = A ∪ B pro neprázdné A, B s Ā ∩ B = ∅ = A ∩ B̄; jinak je souvislá.  
Komponenty = maximální souvislé podmnožiny E; jsou po dvou disjunktní a E je jejich sjednocením.  
E ⊆ ℂ je oblast, je-li neprázdná, otevřená a souvislá. Ω značí otevřenou podmnožinu ℂ.

<a id="k3-92"></a>
### k3-92 · Definice · Komplexní derivace, holomorfní funkce
*I = 3.85 (L4 S5 E4 Q2)*  

f′(z₀) = lim_{z→z₀} (f(z) − f(z₀))/(z − z₀), existuje-li. f je holomorfní (analytická) v Ω, pokud f′(z₀) existuje pro všechna z₀ ∈ Ω; H(Ω) = množina holomorfních funkcí na Ω.  
Součet, součin, složení holomorfních funkcí je holomorfní (stejná pravidla jako v ℝ). zⁿ, exp, sin, cos ∈ H(ℂ); 1/z ∈ H(ℂ \ {0}).

<a id="k3-93"></a>
### k3-93 · Věta · Věta 48 (Cauchyovy–Riemannovy podmínky)
*I = 4.1 (L4 S5 E5 Q2)*  

f(a + ib) = f̃₁(a, b) + i f̃₂(a, b), z = a + ib ∈ Ω.  
(i) Existuje-li f′(z), existují parciální derivace f̃₁, f̃₂ v (a, b) a platí  
∂f̃₁/∂x = ∂f̃₂/∂y, ∂f̃₁/∂y = −∂f̃₂/∂x; navíc f′(z) = ∂f̃₁/∂x + i ∂f̃₂/∂x.  
(ii) Mají-li f̃₁, f̃₂ spojité parciální derivace a platí (C–R), pak f′(z) existuje.

<a id="k3-94"></a>
### k3-94 · Pravda / nepravda · Je z ↦ z̄ holomorfní?
*I = 2.85 (L3 S4 E3 Q1)*  
**Otázka:** f(z) = z̄ je holomorfní na ℂ.  
**Odpověď:** Nepravda  

f̃₁ = x, f̃₂ = −y: ∂f̃₁/∂x = 1 ≠ −1 = ∂f̃₂/∂y, Cauchyovy–Riemannovy podmínky selhávají v každém bodě. Reálná diferencovatelnost (jako zobrazení ℝ² → ℝ²) nestačí.

<a id="k3-95"></a>
### k3-95 · Definice · Mocninná řada, poloměr konvergence
*I = 3.55 (L3 S5 E4 Q2)*  

Mocninná řada o středu a: Σ cₙ(z − a)ⁿ. Existuje R ∈ [0, ∞] takové, že řada konverguje absolutně a stejnoměrně na D(a, r) pro r < R a diverguje pro z ∉ D̄(a, R):  
R = 1 / limsup_{n→∞} |cₙ|^{1/n} (1/0 = ∞, 1/∞ = 0).  
f lze vyjádřit mocninnou řadou v Ω, pokud pro každý kruh D(a, r) ⊆ Ω existuje mocninná řada konvergující k f na D(a, r).

<a id="k3-96"></a>
### k3-96 · Věta · Věta 49 (derivace mocninné řady)
*I = 3.55 (L3 S5 E4 Q2)*  

Lze-li f vyjádřit mocninnou řadou v Ω, pak f ∈ H(Ω) a f′ lze také vyjádřit mocninnou řadou v Ω; pro f(z) = Σ cₙ(z − a)ⁿ na D(a, r) je f′(z) = Σ n cₙ(z − a)^{n−1}.  
Důsledek: f má derivace všech řádů, f^(k)(z) = Σ_{n≥k} n(n−1)⋯(n−k+1)cₙ(z − a)^{n−k}, speciálně cₖ = f^(k)(a)/k!.

<a id="k3-97"></a>
### k3-97 · Definice · Křivka, cesta, integrál podél cesty
*I = 3.35 (L3 S5 E4 Q1)*  

Křivka: spojité γ: [α, β] → X; γ* = γ([α, β]); uzavřená, je-li γ(α) = γ(β).  
Cesta: po částech spojitě diferencovatelná křivka v ℂ. Pro f spojitou na γ*:  
∫_γ f(z) dz = ∫_α^β f(γ(t)) γ′(t) dt.  
Nezávisí na parametrizaci; opačná cesta mění znaménko; |∫_γ f| ≤ ‖f‖_∞ ∫_α^β |γ′(t)| dt (délka cesty).  
Kladně orientovaná kružnice γ(t) = a + re^{it}, t ∈ [0, 2π]: ∫_γ f = ir ∫₀^{2π} f(a + re^{it}) e^{it} dt.

<a id="k3-98"></a>
### k3-98 · Věta · Věta 50 (index bodu vzhledem ke křivce)
*I = 3.85 (L4 S5 E4 Q2)*  

Nechť γ je uzavřená cesta, Ω doplněk γ*. Ind_γ(z) = (1/2πi) ∫_γ dw/(w − z), z ∈ Ω.  
Ind_γ nabývá na Ω celočíselných hodnot, je konstantní na každé komponentě Ω a je roven 0 na neomezené komponentě.  
Příklad: pro kladně orientovanou kružnici je Ind = 1 uvnitř a 0 vně.

<a id="k3-99"></a>
### k3-99 · Věta · Věta 51 (integrál derivace podél uzavřené cesty)
*I = 2.85 (L3 S4 E3 Q1)*  

Nechť F ∈ H(Ω) a F′ je spojitá v Ω. Pak ∫_γ F′(z) dz = 0 pro každou uzavřenou cestu γ v Ω.  
Důsledky: ∫_γ zⁿ dz = 0 pro n ∈ ℕ ∪ {0}; pro 0 ∉ γ* také pro n = −2, −3, … (pro n = −1 obecně ne!).  
(Oprava: ve skriptu „f ∈ H(Ω)“ místo F.)

<a id="k3-100"></a>
### k3-100 · Věta · Věta 52 (Cauchyova věta pro trojúhelník)
*I = 3.65 (L4 S5 E4 Q1)*  

Nechť △ je trojúhelník v Ω, p ∈ Ω, f je spojitá na Ω a f ∈ H(Ω \ {p}). Pak ∫_{∂△} f(z) dz = 0.

<a id="k3-101"></a>
### k3-101 · Věta · Věta 53 (Cauchyova věta pro konvexní množinu)
*I = 3.9 (L4 S5 E5 Q1)*  

Nechť Ω ⊆ ℂ je konvexní otevřená, p ∈ Ω, f spojitá na Ω a f ∈ H(Ω \ {p}). Pak f = F′ pro nějakou F ∈ H(Ω); speciálně ∫_γ f(z) dz = 0 pro každou uzavřenou cestu γ v Ω.

<a id="k3-102"></a>
### k3-102 · Věta · Věta 54 (Cauchyův vzorec pro konvexní množinu)
*I = 4.4 (L5 S5 E5 Q2)*  

Nechť Ω je konvexní otevřená podmnožina ℂ, γ uzavřená cesta v Ω, f ∈ H(Ω). Je-li z ∈ Ω, z ∉ γ*, pak  
f(z) · Ind_γ(z) = (1/2πi) ∫_γ f(ξ)/(ξ − z) dξ.

<a id="k3-103"></a>
### k3-103 · Věta · Věta 55 (holomorfní ⇒ mocninná řada)
*I = 4.4 (L5 S5 E5 Q2)*  

Nechť Ω ⊆ ℂ je otevřená, f ∈ H(Ω). Pak f lze vyjádřit mocninnou řadou v Ω.  
Důsledek: f ∈ H(Ω) ⇒ f′ ∈ H(Ω) (holomorfní funkce má derivace všech řádů).

<a id="k3-104"></a>
### k3-104 · Věta · Věta 56 (Morerova)
*I = 3.1 (L3 S4 E4 Q1)*  

Nechť Ω ⊆ ℂ je otevřená, f spojitá na Ω a ∫_{∂△} f(z) dz = 0 pro každý uzavřený trojúhelník △ ⊆ Ω. Pak f ∈ H(Ω).

<a id="k3-105"></a>
### k3-105 · Věta · Věta 57 (kořeny holomorfní funkce, věta o jednoznačnosti)
*I = 4.1 (L4 S5 E5 Q2)*  

z₀ je hromadný bod M, pokud každé D′(z₀, r) obsahuje bod M.  
Věta 57: Nechť Ω je oblast, f ∈ H(Ω), Z(f) = {a ∈ Ω : f(a) = 0}. Pak buď (i) Z(f) = Ω, nebo (ii) Z(f) nemá hromadný bod v Ω; v tom případě pro každé a ∈ Z(f) existuje jednoznačné m ∈ ℕ s f(z) = (z − a)^m g(z), g ∈ H(Ω), g(a) ≠ 0 (a je m-násobný kořen), a Z(f) je nejvýše spočetná.  
Důsledek: f, g ∈ H(Ω) shodné na množině s hromadným bodem v Ω ⇒ f = g na Ω.  
(Oprava: ve skriptu chybí „nemá“ v (ii).)

<a id="k3-106"></a>
### k3-106 · Co se pokazí? · Věta o jednoznačnosti bez souvislosti
*I = 3.1 (L3 S4 E4 Q1)*  
**Otázka:** Proč věta o jednoznačnosti vyžaduje, aby Ω byla oblast (souvislá)?  

Ω = D(0, 1) ∪ D(3, 1): f ≡ 0 a g = 0 na D(0, 1), g = 1 na D(3, 1) jsou holomorfní na Ω, rovnají se na D(0, 1), ale ne na Ω. Informace se nepřenese přes „mezeru“ mezi komponentami.

<a id="k3-107"></a>
### k3-107 · Věta · Věta 58 (odstranitelná singularita)
*I = 3.1 (L3 S4 E4 Q1)*  

f má v a izolovanou singularitu, je-li a ∈ Ω, f ∈ H(Ω \ {a}); je odstranitelná, lze-li f v a dodefinovat na holomorfní funkci v Ω (např. (z² − 1)/(z − 1) v bodě 1).  
Věta 58: Je-li f ∈ H(Ω \ {a}) omezená na D′(a, r) pro nějaké r > 0, má f v a odstranitelnou singularitu.

<a id="k3-108"></a>
### k3-108 · Věta · Věta 59 (klasifikace izolovaných singularit)
*I = 3.9 (L4 S5 E5 Q1)*  

Nechť a ∈ Ω, f ∈ H(Ω \ {a}). Nastává právě jedna možnost:  
(i) odstranitelná singularita;  
(ii) lim_{z→a} |f(z)| = ∞ – pak existuje jediné m ∈ ℕ s vlastní nenulovou lim (z − a)^m f(z) a c₁, …, c_m (c_m ≠ 0) tak, že f(z) − Σ_{k=1}^m cₖ/(z − a)^k má odstranitelnou singularitu – pól násobnosti m, Σ cₖ/(z − a)^k je hlavní část;  
(iii) pro každé r > 0 s D(a, r) ⊆ Ω je f(D′(a, r)) hustá v ℂ – podstatná singularita (např. e^{1/z} v 0).

<a id="k3-109"></a>
### k3-109 · Věta · Tvrzení (Parsevalova rovnost pro mocninnou řadu)
*I = 2.8 (L3 S3 E3 Q2)*  

Je-li f(z) = Σ cₙ(z − a)ⁿ na D(a, R), pak pro 0 < r < R  
Σ |cₙ|² r^{2n} = (1/2π) ∫_{−π}^{π} |f(a + re^{iθ})|² dθ.

<a id="k3-110"></a>
### k3-110 · Věta · Věta 60 (Liouvilleova)
*I = 3.65 (L4 S4 E5 Q1)*  

f je celá funkce, pokud f ∈ H(ℂ).  
Každá omezená celá funkce je konstantní.

<a id="k3-111"></a>
### k3-111 · Věta · Věta 61 (princip maxima modulu)
*I = 3.85 (L4 S4 E5 Q2)*  

Nechť Ω je oblast, f ∈ H(Ω), D̄(a, r) ⊆ Ω. Pak |f(a)| ≤ max_θ |f(a + re^{iθ})|; rovnost nastává právě tehdy, když f je konstantní na Ω.  
Důsledek: je-li navíc f ≠ 0 na D̄(a, r), pak |f(a)| ≥ min_θ |f(a + re^{iθ})|.

<a id="k3-112"></a>
### k3-112 · Věta · Věta 62 (základní věta algebry)
*I = 3.9 (L5 S3 E5 Q2)*  

Nechť n ∈ ℕ, P(z) = zⁿ + a_{n−1}z^{n−1} + ⋯ + a₁z + a₀, aᵢ ∈ ℂ. Pak P má v ℂ právě n kořenů (počítáno s násobností).  
(Důkaz: z Liouvilleovy věty aplikované na 1/P.)

<a id="k3-113"></a>
### k3-113 · Věta · Věta 63 (Cauchyovy odhady)
*I = 3.1 (L3 S4 E4 Q1)*  

Nechť a ∈ ℂ, R > 0, f ∈ H(D(a, R)), |f(z)| ≤ M na D(a, R). Pak  
|f^(n)(a)| ≤ n! M / Rⁿ, n = 1, 2, …  
Odhad je optimální: f(z) = zⁿ na D(0, 1), M = 1, f^(n)(0) = n!.

<a id="k3-114"></a>
### k3-114 · Věta · Věta 64 (holomorfnost při lokálně stejnoměrné konvergenci)
*I = 3.1 (L3 S4 E4 Q1)*  

fⱼ → f lokálně stejnoměrně, pokud pro každou kompaktní K ⊆ Ω konverguje stejnoměrně na K (např. zⁿ → 0 na D(0, 1), ale ne stejnoměrně na celém D(0, 1)).  
Věta 64: fⱼ ∈ H(Ω), fⱼ → f stejnoměrně na kompaktních podmnožinách Ω ⇒ f ∈ H(Ω) a fⱼ′ → f′ stejnoměrně na kompaktech; důsledek: i fⱼ^(n) → f^(n).

<a id="k3-115"></a>
### k3-115 · Věta · Věta 65 (lokální existence inverzní funkce)
*I = 3.1 (L3 S4 E4 Q1)*  

Nechť φ ∈ H(Ω), z₀ ∈ Ω, φ′(z₀) ≠ 0. Pak existuje r > 0 s D(z₀, r) ⊆ Ω takové, že  
(i) φ je prostá na D(z₀, r),  
(ii) W = φ(D(z₀, r)) je otevřená,  
(iii) φ⁻¹ je holomorfní na W.

<a id="k3-116"></a>
### k3-116 · Věta · Věta 66 (lokální m-násobnost)
*I = 2.85 (L3 S3 E4 Q1)*  

Nechť f ∈ H(D(a, R)) není konstantní, b = f(a) a f − b má v a kořen násobnosti m. Pak existují r ∈ (0, R), ρ > 0 tak, že pro každé w ∈ D′(b, ρ) nabývá f hodnoty w v právě m různých bodech z D(a, r).  
(Např. z^m nabývá každé w ≠ 0 v m bodech.)

<a id="k3-117"></a>
### k3-117 · Věta · Věta 67 (o otevřeném zobrazení, komplexní)
*I = 3.65 (L4 S4 E5 Q1)*  

Nechť Ω je oblast, f ∈ H(Ω) není konstantní na Ω. Pak f je otevřené zobrazení: f(G) je otevřená pro každou otevřenou G ⊆ Ω.

<a id="k3-118"></a>
### k3-118 · Věta · Věta 68 (prostá holomorfní funkce)
*I = 3.1 (L3 S4 E4 Q1)*  

Nechť Ω je oblast, f ∈ H(Ω) prostá na Ω. Pak f′(z) ≠ 0 pro všechna z ∈ Ω a inverzní funkce k f je holomorfní.

<a id="k3-119"></a>
### k3-119 · Pravda / nepravda · f′ ≠ 0 ⇒ prostá?
*I = 3.1 (L3 S4 E4 Q1)*  
**Otázka:** f ∈ H(ℂ), f′ ≠ 0 všude ⇒ f je prostá.  
**Odpověď:** Nepravda  

Opak Věty 68 neplatí: f(z) = e^z má f′ = e^z ≠ 0 všude, ale je 2πi-periodická, tedy není prostá. f′ ≠ 0 dává jen lokální prostotu (Věta 65).

<a id="k3-120"></a>
### k3-120 · Definice · Řetězec, cykl, index cyklu
*I = 2.85 (L3 S4 E3 Q1)*  

Řetězec Γ = γ₁ ∔ ⋯ ∔ γₙ (formální součet cest); cykl, jsou-li všechny γᵢ uzavřené. Γ* = ⋃ γᵢ*.  
∫_Γ f = Σ ∫_{γᵢ} f; Ind_Γ(α) = (1/2πi) ∫_Γ dz/(z − α) = Σ Ind_{γᵢ}(α) pro α ∉ Γ*.  
Obrácením všech cest dostaneme −Γ a ∫_{−Γ} f = −∫_Γ f.

<a id="k3-121"></a>
### k3-121 · Věta · Věta 69 (globální Cauchyova věta a Cauchyův vzorec)
*I = 4.4 (L5 S5 E5 Q2)*  

Nechť Ω ⊆ ℂ je otevřená, f ∈ H(Ω). Je-li Γ cykl v Ω splňující Ind_Γ(α) = 0 pro α ∉ Ω, pak  
f(z) · Ind_Γ(z) = (1/2πi) ∫_Γ f(w)/(w − z) dw, z ∈ Ω \ Γ*,  
a ∫_Γ f(z) dz = 0.  
Důsledek: mají-li cykly Γ₀, Γ₁ stejný index pro všechna α ∉ Ω, je ∫_{Γ₀} f = ∫_{Γ₁} f.

<a id="k3-122"></a>
### k3-122 · Věta · Věta 70 (Maříkova)
*I = 2.3 (L2 S3 E3 Q1)*  

Nechť γ: [α, β] → ℂ je uzavřená cesta, α < u < v < β, a, b ∈ ℂ, |b| = r > 0 a  
(i) γ(u) = a − b, γ(v) = a + b;  
(ii) |γ(s) − a| < r ⇔ u < s < v;  
(iii) |γ(s) − a| = r ⇔ s = u nebo s = v.  
Je-li D(a, r) \ γ* sjednocením dvou oblastí D₊, D₋ s a + bi ∈ D₊, a − bi ∈ D₋, pak Ind_γ(x) = 1 + Ind_γ(w) pro x ∈ D₊, w ∈ D₋.

<a id="k3-123"></a>
### k3-123 · Definice · Homotopie, jednoduše souvislý prostor
*I = 2.85 (L3 S4 E3 Q1)*  

Uzavřené křivky γ₀, γ₁: [0, 1] → X jsou X-homotopické, existuje-li spojité H: [0, 1]² → X s H(s, 0) = γ₀(s), H(s, 1) = γ₁(s), H(0, t) = H(1, t).  
γ₀ je 0-homotopická, je-li homotopická konstantní křivce. X souvislý, v němž je každá uzavřená křivka 0-homotopická, je jednoduše souvislý („nemá díru“). Každá konvexní oblast je jednoduše souvislá.

<a id="k3-124"></a>
### k3-124 · Věta · Věta 71 (index při homotopii)
*I = 3.1 (L3 S4 E4 Q1)*  

Nechť Ω je oblast, Γ₀, Γ₁ jsou Ω-homotopické uzavřené cesty v Ω. Pak Ind_{Γ₁}(α) = Ind_{Γ₀}(α) pro α ∉ Ω.  
Pozn.: je-li Ω jednoduše souvislá, je Ind_Γ(α) = 0 pro α ∉ Ω a každou uzavřenou cestu Γ v Ω – předpoklad globální Cauchyovy věty je pak splněn automaticky.

<a id="k3-125"></a>
### k3-125 · Definice · Meromorfní funkce, reziduum
*I = 3.1 (L3 S4 E4 Q1)*  

f je meromorfní na Ω, existuje-li A ⊆ Ω bez hromadného bodu v Ω s f ∈ H(Ω \ A) a f má pól v každém bodě A (A = ∅ přípustné).  
Je-li Q(z) = Σ_{k=1}^m cₖ/(z − a)^k hlavní část f v pólu a, je Res(f, a) = c₁.

<a id="k3-126"></a>
### k3-126 · Věta · Věta 72 (reziduová věta)
*I = 4.4 (L5 S5 E5 Q2)*  

Nechť f je meromorfní na Ω, A množina jejích pólů. Je-li Γ cykl v Ω \ A splňující Ind_Γ(α) = 0 pro α ∉ Ω, pak  
(1/2πi) ∫_Γ f(z) dz = Σ_{α∈A} Res(f, α) Ind_Γ(α).  
(Pro jednoduše souvislou Ω a uzavřenou cestu je předpoklad splněn.)

<a id="k3-127"></a>
### k3-127 · Věta · Věta 73 (výpočet reziduí)
*I = 3.55 (L3 S4 E5 Q2)*  

f, g holomorfní v prstencovém okolí a.  
(i) f má v a pól násobnosti m ⇒ Res(f, a) = (1/(m−1)!) lim_{z→a} (f(z)(z − a)^m)^{(m−1)}.  
(ii) f, g holomorfní v a, g(a) = 0, g′(a) ≠ 0 ⇒ Res(f/g, a) = f(a)/g′(a).  
(iii) f holomorfní v a, g pól násobnosti 1 ⇒ Res(fg, a) = f(a) Res(g, a).  
(iv) f holomorfní v a, g pól násobnosti m s hlavní částí c₁, …, c_m ⇒ Res(fg, a) = Σ_{k=1}^m f^{(k−1)}(a)/(k−1)! · cₖ.

<a id="k3-128"></a>
### k3-128 · Věta · Jordanovo lemma
*I = 3.05 (L3 S3 E4 Q2)*  

Nechť 0 ≤ α < β ≤ π a f je spojitá na {z : arg z ∈ [α, β], |z| > R} s lim f(z) = 0 pro z → ∞, arg z ∈ [α, β]. Pro r > R nechť φᵣ(t) = re^{it}, t ∈ [α, β]. Pak pro každé x > 0  
lim_{r→∞} ∫_{φᵣ} f(z) e^{ixz} dz = 0.

<a id="k3-129"></a>
### k3-129 · Most · Reálný integrál přes rezidua
*I = 3.5 (L3 S3 E5 Q3)*  
**Otázka:** Jak spočítat ∫₀^∞ cos x/(x² + 1) dx?  

Integruj e^{iz}/(z² + 1) přes [−r, r] a horní půlkružnici. Uvnitř je jediný pól i: Res = e^{−1}/(2i) (Věta 73(ii)). Reziduová věta dává 2πi · e^{−1}/(2i) = π/e; integrál přes oblouk → 0 (Jordanovo lemma). Tedy ∫_{−∞}^{∞} cos x/(x² + 1) = π/e a ∫₀^∞ = π/(2e).  
Podobně ∫_{−∞}^{∞} dx/(x² + 1)² = π/2, ∫₀^{2π} dx/(2 + cos x) = 2π/√3.

<a id="k3-130"></a>
### k3-130 · Definice · Laurentova řada, mezikruží
*I = 3.1 (L3 S4 E4 Q1)*  

Laurentova řada o středu a: Σ_{n=−∞}^{∞} aₙ(z − a)ⁿ; regulární část Σ_{n≥0}, hlavní část Σ_{n≤−1}. Řada konverguje, konvergují-li obě části.  
Mezikruží P(a, r, R) = {z : r < |z − a| < R}.  
Tvrzení: existují r, R ∈ [0, ∞] tak, že regulární část konverguje absolutně pro |z − a| < R (diverguje pro > R) a hlavní část pro |z − a| > r (diverguje pro < r); je-li r < R, řada konverguje absolutně na P(a, r, R) a součet je tam holomorfní.

<a id="k3-131"></a>
### k3-131 · Věta · Věta 74 (Laurentův rozvoj v mezikruží)
*I = 3.65 (L4 S4 E5 Q1)*  

Nechť f je holomorfní v P(a, r, R), r < R. Pak f je na P(a, r, R) součtem Laurentovy řady Σ_{n=−∞}^{∞} aₙ(z − a)ⁿ, která tam konverguje; koeficienty jsou jednoznačné:  
aₙ = (1/2πi) ∫_{φ_ρ} f(z)/(z − a)^{n+1} dz, n ∈ ℤ,  
kde ρ ∈ (r, R) je libovolné a φ_ρ kladně orientovaná kružnice o středu a a poloměru ρ.  
(Oprava: ve skriptu sčítání od n = 0.)

<a id="k3-132"></a>
### k3-132 · Věta · Věta 75 (singularity pomocí Laurentovy řady)
*I = 3.65 (L4 S4 E5 Q1)*  

Nechť f je holomorfní v D′(a, R) s Laurentovou řadou Σ aₙ(z − a)ⁿ. Pak  
(i) odstranitelná singularita ⇔ aₙ = 0 pro všechna n < 0;  
(ii) pól násobnosti m ⇔ a_{−m} ≠ 0 a aₙ = 0 pro n < −m;  
(iii) podstatná singularita ⇔ aₙ ≠ 0 pro nekonečně mnoho n < 0.

<a id="k3-133"></a>
### k3-133 · Stavba · Stavba Cauchyovy teorie
*I = 4.4 (L5 S5 E5 Q2)*  
**Otázka:** Jaký je řetězec od Cauchyovy věty pro trojúhelník k Liouvilleově větě a základní větě algebry?  

1. Cauchy pro trojúhelník (V52): ∫_{∂△} f = 0.  
2. Konvexní Ω (V53): f má primitivní funkci, ∫_γ f = 0.  
3. Cauchyův vzorec (V54): f(z)Ind = (1/2πi)∫ f(ξ)/(ξ − z).  
4. Rozvoj do mocninné řady (V55) ⇒ f′ ∈ H, derivace všech řádů.  
5. Cauchyovy odhady (V63) ⇒ Liouville (V60) ⇒ základní věta algebry (V62).  
6. Větve: jednoznačnost (V57), max. modulu (V61), otevřené zobrazení (V67); globálně: index, cykly (V69), rezidua (V72).

<a id="k3-134"></a>
### k3-134 · Stavba · Stavba teorie Hilbertových prostorů
*I = 4.8 (L5 S5 E5 Q4)*  
**Otázka:** Jaký je řetězec od skalárního součinu k izomorfismu L²(𝕋) ≅ ℓ²(ℤ)?  

1. Skalární součin ⇒ norma, Schwarz, metrika; + úplnost = Hilbertův prostor.  
2. Rovnoběžníkové pravidlo ⇒ prvek s nejmenší normou v uzavřené konvexní E (V24).  
3. ⇒ Ortogonální projekce na uzavřený podprostor (V25) ⇒ Rieszova reprezentace (V26).  
4. Ortonormální množiny: nejlepší aproximace (V27), Bessel + Riesz–Fischer (V28).  
5. Maximalita ⇔ hustý obal ⇔ Parseval (V29); existence báze (V30, Hausdorff) ⇒ H ≅ ℓ²(A).  
6. Aplikace: {e^{int}} je báze L²(𝕋) ⇒ Fourierova řada konverguje v L² a L²(𝕋) ≅ ℓ²(ℤ).

<a id="k3-135"></a>
### k3-135 · Stavba · Baireova věta a její důsledky
*I = 4.4 (L5 S5 E5 Q2)*  
**Otázka:** Které velké věty funkcionální analýzy stojí na Baireově větě a co každá říká?  

Baire (V32): v úplném metrickém prostoru je spočetný průnik hustých otevřených množin hustý.  
⇒ Banach–Steinhaus (V33): rodina omezených operátorů je buď stejnoměrně omezená, nebo bodově neomezená na husté G_δ.  
⇒ Otevřené zobrazení (V34): omezené lineární na mezi Banachovými prostory je otevřené.  
⇒ Spojitost inverze (V35): prostá omezená lineární bijekce má omezenou inverzi.  
Aplikace: existence spojité funkce s divergentní Fourierovou řadou v 0.  
Úplnost (Banachovost) je ve všech podstatná.

<a id="k3-136"></a>
### k3-136 · Stavba · Stavba Fourierovy transformace
*I = 5.0 (L5 S5 E5 Q5)*  
**Otázka:** Jak se buduje Fourierova transformace od L¹ k L²?  

1. L¹: f̂(t) = ∫ f e^{−ixt} dm; posuny/modulace/škálování (V42); konvoluce ↦ součin, derivace ↦ násobení it (V43–44).  
2. f̂ ∈ C₀, ‖f̂‖_∞ ≤ ‖f‖₁ (V45); gaussovka je pevný bod.  
3. Inverze pro f, f̂ ∈ L¹ (V46) ⇒ jednoznačnost.  
4. f ∈ L¹ ∩ L² ⇒ ‖f̂‖₂ = ‖f‖₂; rozšíření na L² limitou (fχ_(−N,N))^.  
5. Plancherel a Parseval na L² (V47): Fourierova transformace je unitární na L².

## Kalkulus 2 (63)

<a id="k2-01"></a>
### k2-01 · Definice · Diferenciální rovnice, řešení, maximální řešení
*I = 2.75 (L2 S4 E3 Q2)*  

Diferenciální rovnice: F(y^(n), y^(n−1), …, y′, y, x) = 0, F reálná funkce n + 2 proměnných.  
Řešení: reálná y na neprázdném otevřeném intervalu I, která má v každém bodě I vlastní n-tou derivaci a splňuje rovnici v každém bodě I.  
Řešení y je maximální, pokud neexistuje řešení z s D(y) ⊊ D(z), které se na D(y) shoduje s y.

<a id="k2-02"></a>
### k2-02 · Věta · Věta 1.1 (lepení řešení)
*I = 2.55 (L2 S4 E3 Q1)*  

Nechť G ⊂ ℝ², [a, A] ∈ G, δ, η > 0, (a − δ, a + η) × {A} ⊂ G, F: G → ℝ spojitá. Nechť y_l řeší y′ = F(x, y) na (a − δ, a), y_r na (a, a + η) a lim_{x→a−} y_l = lim_{x→a+} y_r = A.  
Pak y = y_l na (a − δ, a), y(a) = A, y = y_r na (a, a + η) je řešením na (a − δ, a + η).  
(Důkaz: věta o limitě derivace: y′₋(a) = y′₊(a) = F(a, A).)

<a id="k2-03"></a>
### k2-03 · Definice · Rovnice se separovanými proměnnými – algoritmus
*I = 3.55 (L3 S4 E5 Q2)*  

y′ = g(y)h(x), g, h spojité.  
(a) Maximální otevřené intervaly I ⊆ D(h).  
(b) Nulové body g: g(c) = 0 ⇒ y ≡ c je (singulární/stacionární) řešení.  
(c) Maximální otevřené intervaly J, kde g ≠ 0.  
(d) Na I × J: y′/g(y) = h(x); H primitivní k h, G primitivní k 1/g; G(y(x)) = H(x) + c.  
(e) Pro c ∈ ℝ maximální otevřené intervaly v {x ∈ I : H(x) + c ∈ G(J)}; tam y = G⁻¹(H(x) + c) (G je ryze monotónní).  
(f) Z řešení z (e) a (b) slepíme maximální řešení (Věta 1.1).

<a id="k2-04"></a>
### k2-04 · Věta · Věta 1.2 (řešení rovnice se separovanými proměnnými)
*I = 3.1 (L3 S4 E4 Q1)*  

Nechť a < b, c < d (v ℝ*), [x₀, y₀] ∈ (a, b) × (c, d), h: (a, b) → ℝ spojitá, g: (c, d) → ℝ spojitá a nenulová. H(x) = ∫_{x₀}^x h, G(y) = ∫_{y₀}^y 1/g.  
Pak existuje právě jedno maximální řešení y rovnice y′ = g(y)h(x) s y(x₀) = y₀. Jeho definiční interval I je maximální ze všech (x₀ − δ, x₀ + η) ⊂ (a, b) s H(x) ∈ G((c, d)) pro x ∈ I.

<a id="k2-05"></a>
### k2-05 · Věta · Lineární rovnice 1. řádu – metoda a Věta 1.3
*I = 4.5 (L4 S5 E5 Q4)*  

y′ + p(x)y = q(x), p, q spojité na (a, b).  
1. Homogenní: y = K e^{−P(x)}, K ∈ ℝ, P primitivní k p.  
2. Obecné: y = y_p + K e^{−P(x)}; je-li c(x) primitivní k q(x)e^{P(x)}, pak y_p = c(x)e^{−P(x)} (variace konstanty).  
3. y(x₀) = y₀: K = (y₀ − y_p(x₀))e^{P(x₀)}.  
Věta 1.3: pro x₀ ∈ (a, b), y₀ ∈ ℝ existuje právě jedno maximální řešení s y(x₀) = y₀.  
(Odvození metody bude zkoušeno.)

<a id="k2-06"></a>
### k2-06 · Věta · Věta 1.4 (existence pro lineární rovnice 2. řádu)
*I = 3.55 (L3 S5 E4 Q2)*  

y″ + p(x)y′ + q(x)y = r(x), p, q, r spojité na (a, b).  
Pro t₀ ∈ (a, b), z₀, z₁ ∈ ℝ existuje právě jedno maximální řešení s y(t₀) = z₀, y′(t₀) = z₁; je definováno na celém (a, b).

<a id="k2-07"></a>
### k2-07 · Věta · Věta 1.5 (struktura řešení lineární rovnice 2. řádu)
*I = 4.1 (L4 S5 E5 Q2)*  

(i) Řešení homogenní rovnice y″ + py′ + qy = 0 tvoří vektorový podprostor C²((a, b)) dimenze 2.  
(ii) Je-li y_p partikulární řešení nehomogenní rovnice, je obecné řešení {y_h + y_p : y_h řeší homogenní rovnici}.  
Důkaz (i): L(y) = (y(x₀), y′(x₀)) je lineární bijekce V → ℝ² (Věta 1.4), tedy dim V = 2.  
Báze = fundamentální systém; obecné řešení y_p + C₁y₁ + C₂y₂.

<a id="k2-08"></a>
### k2-08 · Věta · Věta 1.6 (Wronského determinant)
*I = 3.35 (L3 S4 E5 Q1)*  

Nechť y₁, y₂ řeší y″ + py′ + qy = 0 na (a, b). Ekvivalentní:  
(i) y₁, y₂ jsou lineárně nezávislé;  
(ii) W(x) = det[[y₁, y₂], [y₁′, y₂′]] je nenulový alespoň v jednom bodě (a, b) (pak je nenulový všude).  
Klíč důkazu: nulový W v x₀ ⇒ netriviální αy₁ + βy₂ s nulovou počáteční podmínkou ⇒ ≡ 0 z jednoznačnosti.

<a id="k2-09"></a>
### k2-09 · Věta · Věta 1.7 (variace konstant)
*I = 3.1 (L3 S4 E4 Q1)*  

Nechť y₁, y₂ je fundamentální systém y″ + py′ + qy = 0. Existují-li c₁, c₂ s vlastní derivací na (a, b) splňující  
c₁′y₁ + c₂′y₂ = 0,  
c₁′y₁′ + c₂′y₂′ = r,  
pak y_p = c₁y₁ + c₂y₂ řeší y″ + py′ + qy = r.

<a id="k2-10"></a>
### k2-10 · Věta · Věta 1.8 (fundamentální systém pro konstantní koeficienty)
*I = 3.75 (L3 S4 E5 Q3)*  

y″ + py′ + qy = 0, p, q ∈ ℝ; charakteristický polynom χ(λ) = λ² + pλ + q, kořeny λ₁, λ₂.  
(i) různé reálné: e^{λ₁x}, e^{λ₂x};  
(ii) λ₁ = λ₂: e^{λ₁x}, x e^{λ₁x};  
(iii) λ₁,₂ = α ± βi: e^{αx} sin(βx), e^{αx} cos(βx).  
(Ověření: y″ + py′ + qy = e^{λx}χ(λ) = 0; Wronskián (λ₂ − λ₁)e^{(λ₁+λ₂)x} ≠ 0.)

<a id="k2-11"></a>
### k2-11 · Věta · Věta 1.9 (speciální pravá strana)
*I = 2.8 (L2 S3 E5 Q1)*  

Je-li r(x) = e^{ax}(P(x) cos bx + Q(x) sin bx), a, b ∈ ℝ, P, Q polynomy, existuje řešení y″ + py′ + qy = r ve tvaru  
y_p = x^m e^{ax}(R(x) sin bx + S(x) cos bx),  
kde st R, st S ≤ max{st P, st Q} a m je násobnost a + bi jako kořene charakteristického polynomu.

<a id="k2-12"></a>
### k2-12 · Most · Aplikace lineárních ODR 1. řádu
*I = 2.65 (L2 S2 E3 Q4)*  
**Otázka:** Jaký společný tvar mají Malthusův model, radioaktivní rozpad a lineární dietní model?  

Malthus: p′ = ap ⇒ p(t) = p(0)e^{at}. Rozpad: M′ = −aM ⇒ M(t) = M(0)e^{−at}, poločas T = log 2 / a.  
Dieta: w′ = (c − 35w)/7000 ⇒ w(t) = c/35 + (w(0) − c/35)e^{−0.005t} – exponenciální relaxace k rovnovážnému stavu.  
Ve financích totéž: spojité úročení V′ = rV ⇒ V(t) = V(0)e^{rt}.

<a id="k2-13"></a>
### k2-13 · Definice · Bodová a stejnoměrná konvergence
*I = 3.55 (L3 S5 E4 Q2)*  

fₙ → f bodově na E: ∀x ∈ E ∀ε > 0 ∃n₀ ∀n ≥ n₀: |fₙ(x) − f(x)| < ε.  
fₙ ⇉ f stejnoměrně na E: ∀ε > 0 ∃n₀ ∀x ∈ E ∀n ≥ n₀: |fₙ(x) − f(x)| < ε.  
Tvrzení 2.1: stejnoměrná konvergence ⇒ bodová. Pro řady totéž přes částečné součty.

<a id="k2-14"></a>
### k2-14 · Věta · Věta 2.2 (kritérium stejnoměrné konvergence)
*I = 3.6 (L3 S5 E5 Q1)*  

Nechť σₙ = sup_{x∈E} |fₙ(x) − f(x)|. Pak fₙ ⇉ f na E právě tehdy, když lim σₙ = 0.

<a id="k2-15"></a>
### k2-15 · Co se pokazí? · Bodově, ale ne stejnoměrně
*I = 3.1 (L3 S4 E4 Q1)*  
**Otázka:** Proč fₙ(x) = xⁿ na [0, 1] nekonverguje stejnoměrně?  

Bodová limita: f = 0 na [0, 1), f(1) = 1. Pro xₙ = 2^{−1/n} je |fₙ(xₙ) − f(xₙ)| = 1/2, tedy σₙ ≥ 1/2 ↛ 0.  
Navíc limita je nespojitá, ačkoli všechna fₙ jsou spojitá – což by stejnoměrná konvergence vyloučila (Věta 2.3).

<a id="k2-16"></a>
### k2-16 · Věta · Věta 2.3 (zachování spojitosti při stejnoměrné konvergenci)
*I = 4.1 (L4 S5 E5 Q2)*  

Nechť fₙ jsou reálné spojité funkce na neprázdné E ⊂ ℝ a fₙ ⇉ f na E. Pak f je spojitá.  
Důkaz: |f(x) − f(a)| ≤ |f(x) − f_{n₀}(x)| + |f_{n₀}(x) − f_{n₀}(a)| + |f_{n₀}(a) − f(a)| < 3ε.  
Věta 2.5: totéž pro součet stejnoměrně konvergentní řady spojitých funkcí.

<a id="k2-17"></a>
### k2-17 · Věta · Věta 2.4 (Weierstrassovo kritérium)
*I = 3.8 (L3 S5 E5 Q2)*  

Nechť Σ fₙ je řada reálných funkcí na E, σₙ = sup_{x∈E} |fₙ(x)|. Je-li Σ σₙ < ∞, pak Σ fₙ konverguje stejnoměrně na E.

<a id="k2-18"></a>
### k2-18 · Věta · Věta 2.6 (prohození limit)
*I = 3.1 (L3 S4 E4 Q1)*  

Je-li Σ fₙ řada spojitých reálných funkcí na omezeném (a, b), stejnoměrně konvergentní na (a, b), a pro každé n existuje vlastní lim_{x→a+} fₙ(x), pak  
Σ lim_{x→a+} fₙ(x) = lim_{x→a+} Σ fₙ(x).

<a id="k2-19"></a>
### k2-19 · Věta · Věta 2.7 (záměna sumy a derivace)
*I = 3.8 (L3 S5 E5 Q2)*  

Nechť fₙ jsou reálné spojité na omezeném (a, b) a  
1. fₙ má vlastní derivaci na (a, b),  
2. existuje x₀ ∈ (a, b), v němž Σ fₙ(x₀) konverguje,  
3. Σ fₙ′ konverguje stejnoměrně na (a, b).  
Pak Σ fₙ konverguje stejnoměrně na (a, b) a (Σ fₙ)′(x) = Σ fₙ′(x).  
(Stejnoměrnost se vyžaduje pro řadu derivací, ne pro původní řadu.)

<a id="k2-20"></a>
### k2-20 · Věta · Věta 2.8 (záměna sumy a integrálu)
*I = 3.1 (L3 S4 E4 Q1)*  

Nechť fₙ jsou reálné spojité na omezeném (a, b), každá má konvergentní Newtonův integrál a Σ fₙ ⇉ f na (a, b). Pak f má konvergentní Newtonův integrál a  
Σ (N)∫_a^b fₙ = (N)∫_a^b Σ fₙ.

<a id="k2-21"></a>
### k2-21 · Věta · Věta 2.9 (poloměr konvergence mocninné řady)
*I = 4.3 (L4 S5 E5 Q3)*  

Pro Σ aₙ(x − a)ⁿ existuje právě jedno ϱ ∈ [0, ∞] takové, že řada absolutně konverguje pro |x − a| < ϱ a diverguje pro |x − a| > ϱ;  
ϱ = 1 / limsup |aₙ|^{1/n} (1/0 = ∞, 1/∞ = 0).  
Fakt 2.10: existuje-li lim a_{n+1}/aₙ (aₙ ≥ 0), existuje i lim aₙ^{1/n} a rovnají se.

<a id="k2-22"></a>
### k2-22 · Věta · Věta 2.11 (derivace a integrace mocninné řady)
*I = 4.3 (L4 S5 E5 Q3)*  

Nechť ϱ je poloměr konvergence Σ aₙ(x − a)ⁿ. Řady Σ n aₙ(x − a)^{n−1} a Σ aₙ/(n+1) (x − a)^{n+1} mají týž poloměr ϱ. Pro |x − a| < ϱ a f(x) = Σ aₙ(x − a)ⁿ:  
1. f′(x) = Σ n aₙ(x − a)^{n−1};  
2. Σ aₙ/(n+1) (x − a)^{n+1} je primitivní k f na (a − ϱ, a + ϱ).  
Speciálně f^(n)(a) = n! aₙ. (Důkaz 1. bude zkoušen.)

<a id="k2-23"></a>
### k2-23 · Věta · Věta 2.12 (Abelova)
*I = 3.55 (L3 S4 E5 Q2)*  

Nechť ϱ ∈ (0, ∞) je poloměr konvergence Σ aₙ(x − a)ⁿ.  
(a) Konverguje-li Σ aₙϱⁿ, pak lim_{x→(a+ϱ)−} Σ aₙ(x − a)ⁿ = Σ aₙϱⁿ.  
(b) Konverguje-li Σ aₙ(−ϱ)ⁿ, pak lim_{x→(a−ϱ)+} Σ aₙ(x − a)ⁿ = Σ aₙ(−ϱ)ⁿ.  
(Použití: Σ (−1)ⁿ⁺¹/n = log 2 z rozvoje log(1 + x) v x → 1−.)

<a id="k2-24"></a>
### k2-24 · Definice · Algebra, σ-algebra, měřitelný prostor
*I = 4.25 (L4 S5 E4 Q4)*  

Systém 𝒜 podmnožin X je algebra, pokud ∅, X ∈ 𝒜; E ∈ 𝒜 ⇒ X \ E ∈ 𝒜; E₁, E₂ ∈ 𝒜 ⇒ E₁ ∪ E₂ ∈ 𝒜.  
σ-algebra navíc: Eₙ ∈ 𝒜 ⇒ ⋃ Eₙ ∈ 𝒜. (X, 𝒜) je měřitelný prostor, prvky 𝒜 měřitelné množiny.  
Tvrzení 3.1: algebra je uzavřená na konečné, σ-algebra na spočetné průniky (De Morgan).

<a id="k2-25"></a>
### k2-25 · Definice · Míra, prostor s mírou
*I = 4.75 (L5 S5 E4 Q5)*  

μ: 𝒜 → [0, ∞] je míra, pokud μ(∅) = 0 a pro po dvou disjunktní Eₙ ∈ 𝒜: μ(⋃ Eₙ) = Σ μ(Eₙ) (σ-aditivita).  
(X, 𝒜, μ) je prostor s mírou. Příklad: počítací míra.  
μ je úplná, pokud každá podmnožina množiny míry nula je měřitelná.

<a id="k2-26"></a>
### k2-26 · Věta · Věta 3.2 (vlastnosti míry)
*I = 4.5 (L4 S5 E5 Q4)*  

1. A ⊂ B ⇒ μ(A) ≤ μ(B); je-li μ(B \ A) < ∞, pak μ(A) = μ(B) − μ(B \ A).  
2. μ(⋃ Aₙ) ≤ Σ μ(Aₙ) (σ-subaditivita).  
3. Aₙ rostoucí ⇒ μ(⋃ Aₙ) = lim μ(Aₙ) (spojitost zdola).  
4. Aₙ klesající, μ(A₁) < ∞ ⇒ μ(⋂ Aₙ) = lim μ(Aₙ) (spojitost shora).  
(Důkaz: zdisjunktnění Bₙ = Aₙ \ ⋃_{k<n} Aₖ.)

<a id="k2-27"></a>
### k2-27 · Co se pokazí? · Spojitost míry shora bez konečnosti
*I = 3.5 (L3 S4 E4 Q3)*  
**Otázka:** Proč Věta 3.2(4) požaduje μ(A₁) < ∞?  

Aₙ = [n, ∞) v ℝ s Lebesgueovou mírou: λ(Aₙ) = ∞ pro všechna n, ale ⋂ Aₙ = ∅, tedy λ(⋂ Aₙ) = 0 ≠ lim λ(Aₙ) = ∞. V důkazu se odčítá μ(A₁), což vyžaduje konečnost.

<a id="k2-28"></a>
### k2-28 · Definice · Vnější míra, Lebesgueova vnější míra
*I = 3.85 (L4 S5 E4 Q2)*  

Délka intervalu ℓ(I) = |b − a| (∞ pro neomezený); objem n-rozměrného intervalu ℓⁿ(Q) = ℓ(I₁)⋯ℓ(Iₙ).  
Vnější míra na X: ν: 𝒫(X) → [0, ∞], ν(∅) = 0, A ⊂ B ⇒ ν(A) ≤ ν(B), ν(⋃ Aₙ) ≤ Σ ν(Aₙ).  
Lebesgueova vnější míra: λ*(A) = inf{Σ ℓⁿ(Qⱼ) : Qⱼ n-rozměrné intervaly, ⋃ Qⱼ ⊃ A}.

<a id="k2-29"></a>
### k2-29 · Definice · Carathéodoryho měřitelnost a Věta 3.3
*I = 4.6 (L5 S5 E5 Q3)*  

Nechť ν je vnější míra na X. M ⊂ X je ν-měřitelná (podle Carathéodoryho), jestliže pro každou testovací T ⊂ X:  
ν(T) = ν(T ∩ M) + ν(T \ M).  
M(ν) = systém měřitelných množin.  
Věta 3.3: M(ν) je σ-algebra a A ↦ ν(A) na M(ν) je úplná míra.

<a id="k2-30"></a>
### k2-30 · Definice · Lebesgueova míra, borelovské množiny
*I = 4.6 (L5 S5 E5 Q3)*  

λⁿ = restrikce λ* na M(λ*) (Lebesgueova míra na ℝⁿ); prvky M(λ*) jsou lebesgueovsky měřitelné.  
B(ℝⁿ) = nejmenší σ-algebra obsahující otevřené množiny (borelovské množiny). Lemma 3.4: A, B borelovské ⇒ A × B borelovská.  
Tvrzení 3.5: borelovské ⊂ lebesgueovsky měřitelné; λⁿ je úplná; λⁿ(Q) = ℓⁿ(Q) pro intervaly; λⁿ je translačně invariantní.

<a id="k2-31"></a>
### k2-31 · Stavba · Konstrukce Lebesgueovy míry
*I = 4.6 (L5 S5 E5 Q3)*  
**Otázka:** Jak se od délky intervalu dostaneme k Lebesgueově míře? Co přináší každý krok?  

1. Objem intervalu ℓⁿ(Q) – jen pro intervaly.  
2. Lebesgueova vnější míra λ* = inf součtů objemů pokrytí – definovaná pro všechny množiny, ale jen σ-subaditivní, ne aditivní.  
3. Carathéodoryho kritérium ν(T) = ν(T ∩ M) + ν(T \ M) vybere „dobré“ množiny.  
4. Věta 3.3: M(λ*) je σ-algebra a λ* na ní je úplná (σ-aditivní) míra = λⁿ.  
5. Kontrola: borelovské množiny jsou měřitelné, λⁿ(Q) = ℓⁿ(Q), translační invariance (T3.5).  
Stejné schéma: Lebesgueova–Stieltjesova míra (ℓ nahradí φ(b) − φ(a)).

<a id="k2-32"></a>
### k2-32 · Definice · Měřitelné zobrazení, charakteristická funkce
*I = 4.25 (L4 S5 E4 Q4)*  

χ_A(x) = 1 pro x ∈ A, 0 jinak. {f ∈ M} = {x : f(x) ∈ M}.  
f: X → Y je (𝒜, 𝒜₂)-měřitelné, pokud {f ∈ E} ∈ 𝒜 pro každou E ∈ 𝒜₂ (pro X = ℝⁿ standardně B(ℝⁿ)).  
Věta 3.6: f: X → ℝ ∪ {±∞} s f⁻¹(I) ∈ 𝒜 pro každý otevřený interval I je měřitelná. (Důkaz: {E : f⁻¹(E) ∈ 𝒜} je σ-algebra obsahující otevřené množiny.)

<a id="k2-33"></a>
### k2-33 · Věta · Tvrzení 3.7 (měřitelné funkce)
*I = 3.55 (L3 S5 E4 Q2)*  

(i) f spojitá na G ⊂ ℝⁿ ⇒ měřitelná.  
(ii) Monotónní f: ℝ → ℝ je měřitelná.  
(iii) χ_A je měřitelná pro A ∈ 𝒜.  
(iv) Složení měřitelných je měřitelné.  
(v) Součet, součin, podíl, max, min konečně mnoha měřitelných je měřitelné.  
(vi) sup fₙ, inf fₙ, limsup fₙ, liminf fₙ (a lim fₙ, existuje-li) jsou měřitelné.

<a id="k2-34"></a>
### k2-34 · Definice · Lebesgueův integrál
*I = 5.0 (L5 S5 E5 Q5)*  

f⁺ = max{f, 0}, f⁻ = max{−f, 0}; f = f⁺ − f⁻, |f| = f⁺ + f⁻. Rozklad E: konečně mnoho po dvou disjunktních Aⱼ ∈ 𝒜 s ⋃ Aⱼ = E.  
1. f ≥ 0: ∫_X f dμ = sup{Σ aⱼ μ(Aⱼ) : {Aⱼ} rozklad X, 0 ≤ aⱼ ≤ f na Aⱼ} (0 · ∞ = 0).  
2. Obecně ∫ f = ∫ f⁺ − ∫ f⁻, má-li rozdíl smysl.  
3. ∫_E f dμ = ∫_X f χ_{E∩D(f)} dμ.  
Konečný integrál ⇔ f ∈ L¹(E). „Skoro všude“ = až na množinu míry nula.

<a id="k2-35"></a>
### k2-35 · Věta · Věta 3.8 (základní vlastnosti Lebesgueova integrálu)
*I = 4.0 (L3 S5 E5 Q3)*  

(i) ∫_X χ_E dμ = μ(E); (ii) aditivita přes rozklad E = D₁ ∪ D₂; (iii) linearita (má-li pravá strana smysl);  
(iv) ∫_E f = 0, je-li μ(E) = 0 nebo f = 0 s.v. na E;  
(v) ∫_E |f| < ∞ ⇒ |f| < ∞ s.v. na E;  
(vi) μ(E) < ∞, f omezená ⇒ ∫_E f konverguje, ∫_E |f| ≤ sup |f| · μ(E);  
(vii) ∫_E f konverguje ⇔ ∫_E |f| konverguje;  
(viii) f ≤ g s.v. ⇒ ∫ f ≤ ∫ g; (ix) |∫_E f| ≤ ∫_E |f|.  
(Důkazy (i) a (iv) zkoušeny.)

<a id="k2-36"></a>
### k2-36 · Věta · Věty 3.9 a 3.10 (Newton, Riemann vs. Lebesgue)
*I = 3.3 (L3 S4 E4 Q2)*  

3.9: Je-li f nezáporná spojitá na (a, b), pak (N)∫_a^b f konverguje právě když konverguje Lebesgueův integrál; pak se rovnají.  
3.10: Je-li f riemannovsky integrovatelná na [a, b], pak Lebesgueův integrál konverguje a rovná se Riemannovu.  
(Moderní „integrál“ bez přívlastku = Lebesgueův.)

<a id="k2-37"></a>
### k2-37 · Věta · Věta 3.12 (Fubiniova)
*I = 4.8 (L5 S5 E5 Q4)*  

Lemma 3.11: E ⊂ ℝⁿ, F ⊂ ℝᵐ měřitelné ⇒ E × F měřitelná, λ^{n+m}(E × F) = λⁿ(E)λᵐ(F).  
Řezy: E^{x,*} = {y : (x, y) ∈ E}, E^{*,y} = {x : (x, y) ∈ E}.  
Fubini: E ⊂ ℝ^{n+m} měřitelná, f: E → ℝ měřitelná a ∫_E f dλ^{n+m} má smysl. Pak  
∫_E f dλ^{n+m} = ∫_{ℝⁿ} (∫_{E^{x,*}} f(x, y) dλᵐ(y)) dλⁿ(x) = ∫_{ℝᵐ} (∫_{E^{*,y}} f(x, y) dλⁿ(x)) dλᵐ(y).  
Speciálně platí, je-li f ≥ 0 nebo je-li některý z integrálů |f| (celkový či dvojnásobné) konečný.

<a id="k2-38"></a>
### k2-38 · Věta · Věta 3.13 (o substituci)
*I = 4.3 (L4 S5 E5 Q3)*  

Jacobiho matice φ = (φ₁, …, φₙ) ∈ C¹(G): (∂φᵢ/∂xⱼ(t)); φ je regulární, má-li v každém bodě hodnost n; J_φ(t) = jakobián.  
Věta: G ⊂ ℝⁿ otevřená, φ: G → ℝⁿ prosté regulární, f funkce na E ⊂ φ(G). Pak  
∫_E f(x) dλⁿ(x) = ∫_{φ⁻¹(E)} f(φ(t)) |J_φ(t)| dλⁿ(t),  
má-li alespoň jedna strana smysl.

<a id="k2-39"></a>
### k2-39 · Věta · Věta 3.14 (zobecněné polární souřadnice)
*I = 3.55 (L3 S4 E5 Q2)*  

a, b > 0, G = {(r, α) : r > 0, α ∈ (−π, π)}, φ(r, α) = (ar cos α, br sin α). Pak φ je prosté regulární, |J_φ| = abr a  
∫_E f(x, y) dλ² = ∫_{G∩φ⁻¹(E)} abr · f(ar cos α, br sin α) dλ²(r, α).  
(Polopřímka (−∞, 0] × {0} mimo obraz má míru nula. Důkaz zkoušen.)

<a id="k2-40"></a>
### k2-40 · Věta · Věty 3.15 a 3.16 (válcové a sférické souřadnice)
*I = 2.55 (L2 S3 E4 Q1)*  

Válcové: φ(r, α, z) = (ar cos α, br sin α, z), |J| = abr.  
Sférické: G = {r > 0, α ∈ (−π, π), β ∈ (−π/2, π/2)}, φ(r, α, β) = (ar cos α cos β, br sin α cos β, cr sin β), |J| = abc r² cos β.  
V obou případech prosté regulární a ∫_E f = ∫_{G∩φ⁻¹(E)} f(φ)|J|.

<a id="k2-41"></a>
### k2-41 · Věta · Věta 3.17 (Gaussův integrál)
*I = 4.45 (L4 S4 E5 Q5)*  

∫₀^∞ e^{−x²} dx = √π / 2.  
Důkaz (zkoušen): I² = ∫∫_{(0,∞)²} e^{−(x²+y²)} (Fubini) = ∫₀^{π/2}∫₀^∞ r e^{−r²} dr dα (polární) = (π/2)(1/2) = π/4.

<a id="k2-42"></a>
### k2-42 · Definice · Lebesgueova–Stieltjesova funkce intervalu (LSFI) a Věta 3.18
*I = 3.7 (L3 S4 E4 Q4)*  

ℐ = intervaly (a, b], −∞ < a ≤ b < ∞. m: ℐ → [0, ∞) je LSFI, jestliže a ≤ b ≤ c ⇒ m((a, c]) = m((a, b]) + m((b, c]) a b ↦ m((a, b]) je zprava spojitá na [a, ∞).  
Věta 3.18: m je LSFI ⇔ existuje zprava spojitá neklesající φ: ℝ → ℝ s m((a, b]) = φ(b) − φ(a). (Důkaz: φ(x) = m((0, x]) pro x ≥ 0, −m((x, 0]) pro x < 0.)

<a id="k2-43"></a>
### k2-43 · Definice · Lebesgueova–Stieltjesova míra a integrál
*I = 3.9 (L3 S4 E4 Q5)*  

m*(A) = inf{Σ m(Iⱼ) : Iⱼ ∈ ℐ, ⋃ Iⱼ ⊃ A} je vnější míra (L3.19); restrikce na M(m*) je Lebesgueova–Stieltjesova míra; Věta 3.20: úplná, borelovské množiny měřitelné, μ = m na ℐ.  
μ_φ = LS míra generovaná zprava spojitou neklesající φ (pro φ(x) = x Lebesgueova míra).  
(LS)∫_a^b f dφ = ∫_{(a,b]} f dμ_φ. Pro obecné neklesající φ bereme φ̃(x) = φ(x+).  
(Oprava: ve skriptu „φ(b) − φ(b)“ místo φ(b) − φ(a).)

<a id="k2-44"></a>
### k2-44 · Věta · Fakt 3.23 (míra intervalů pro μ_φ)
*I = 3.95 (L3 S4 E5 Q4)*  

φ neklesající, a < b:  
(i) μ_φ((a, b]) = φ(b+) − φ(a+);  
(ii) μ_φ({b}) = φ(b+) − φ(b−) (skok);  
(iii) μ_φ([a, b]) = φ(b+) − φ(a−);  
(iv) μ_φ([a, b)) = φ(b−) − φ(a−);  
(v) μ_φ((a, b)) = φ(b−) − φ(a+).  
(Důkaz zkoušen: (ii) spojitostí míry shora, zbytek rozklady.)

<a id="k2-45"></a>
### k2-45 · Věta · Věty 3.21 a 3.22 (RS vztah, per partes)
*I = 3.25 (L3 S3 E4 Q3)*  

3.21: g: [a, b] → ℝ zprava spojitá neklesající; má-li f Riemannův–Stieltjesův integrál vzhledem ke g, má i LS integrál podle μ_g přes (a, b] a rovnají se.  
3.22 (per partes): f, g: [a, b] → ℝ zprava spojité neklesající ⇒  
∫_a^b f(x) dg(x) = [fg]_a^b − ∫_a^b g(x−) df(x).

<a id="k2-46"></a>
### k2-46 · Co se pokazí? · LS integrál existuje, RS ne
*I = 3.05 (L3 S3 E4 Q2)*  
**Otázka:** Uveď funkci, která má Lebesgueův–Stieltjesův integrál, ale ne Riemannův–Stieltjesův.  

f = χ_{{1}} na [0, 1] (f(1) = 1, jinak 0): (LS)∫₀¹ f df = 1 (skok v 1 nese míru 1 a f(1) = 1), ale (RS)∫₀¹ f df neexistuje – f a integrátor mají společný bod nespojitosti.

<a id="k2-47"></a>
### k2-47 · Věta · Věta 3.24 (pravidla pro LS integrál)
*I = 3.95 (L3 S4 E5 Q4)*  

φ = rozdíl omezených neklesajících funkcí (omezená variace), f omezená měřitelná.  
1. Aditivita přes disjunktní rozklad intervalu.  
2. Linearita v integrátoru: φ = Σ cⱼgⱼ ⇒ ∫ f dφ = Σ cⱼ ∫ f dgⱼ.  
3. φ spojitá v c ⇒ ∫_a^c = ∫_{(a,c)}, ∫_c^b = ∫_{[c,b]}.  
4. φ konstantní na otevřeném I ⇒ ∫_I f dφ = 0.  
5. ∫_{[c,c]} f dφ = f(c)(φ(c+) − φ(c−)).  
6. f ∈ C(I), φ ∈ C¹(I) ⇒ ∫_I f dφ = ∫_I f φ′ dx.

<a id="k2-48"></a>
### k2-48 · Věta · Známé integrály (konvergence)
*I = 3.75 (L3 S4 E5 Q3)*  

∫₂^∞ dx/(xᵖ (log x)^q) konverguje ⇔ p > 1, nebo p = 1 a q > 1. (Důkaz zkoušen.)  
∫₀^{1/2} dx/(xᵖ |log x|^q) konverguje ⇔ p < 1, nebo p = 1 a q > 1.  
∫₀^∞ e^{−x} x^{s−1} (log x)^k dx konverguje ⇔ s > 0 (k ∈ ℕ ∪ {0}). (Důkaz zkoušen.)

<a id="k2-49"></a>
### k2-49 · Věta · Věta 3.25 (stejnoměrná konvergence a integrál)
*I = 3.5 (L3 S4 E4 Q3)*  

E ∈ 𝒜, fⱼ měřitelné, fⱼ ⇉ f na E, μ(E) < ∞ a ∫_E f dμ existuje. Pak lim_j ∫_E fⱼ dμ = ∫_E f dμ.

<a id="k2-50"></a>
### k2-50 · Věta · Věta 3.26 (Leviho věta o monotónní konvergenci)
*I = 4.8 (L5 S5 E5 Q4)*  

E ∈ 𝒜, fⱼ měřitelné, {fⱼ} bodově konverguje na E, ∫_E f₁ dμ > −∞ a f₁ ≤ f₂ ≤ ⋯. Pak  
∫_E lim fⱼ dμ = lim ∫_E fⱼ dμ.

<a id="k2-51"></a>
### k2-51 · Věta · Věta 3.27 (Lebesgueova věta o majorizované konvergenci)
*I = 5.0 (L5 S5 E5 Q5)*  

E ∈ 𝒜, fⱼ měřitelné, {fⱼ} konverguje bodově skoro všude na E a existuje integrovatelná g (majoranta) s |fⱼ(x)| ≤ g(x) pro všechna j, x. Pak  
∫_E lim fⱼ dμ = lim ∫_E fⱼ dμ.

<a id="k2-52"></a>
### k2-52 · Co se pokazí? · Bez majoranty
*I = 4.3 (L4 S5 E5 Q3)*  
**Otázka:** Najdi fⱼ → 0 bodově s ∫ fⱼ ↛ 0. Který předpoklad Lebesgueovy věty selhává?  

fⱼ = j · χ_(0, 1/j) na (0, 1): fⱼ(x) → 0 pro každé x, ale ∫ fⱼ = 1. Neexistuje integrovatelná majoranta (sup_j fⱼ ≈ 1/x není integrovatelná na (0, 1)). Hmota se koncentruje do bodu.  
Také fⱼ = χ_(j, j+1) na ℝ: hmota uteče do nekonečna.

<a id="k2-53"></a>
### k2-53 · Věta · Lebesgueova věta pro řady a postačující podmínky
*I = 4.3 (L4 S5 E5 Q3)*  

Důsledek: Σ fⱼ konverguje s.v. na E a |Σ_{j≤N} fⱼ| ≤ g integrovatelná pro všechna N ⇒ ∫_E Σ fⱼ = Σ ∫_E fⱼ.  
Postačí kterákoli z podmínek:  
1. fⱼ = a qʲ, |q| < 1, ∫_E a/(1 − q) konverguje;  
2. Σ ∫_E |fⱼ| < ∞ nebo ∫_E Σ |fⱼ| < ∞;  
3. fⱼ = (−1)ʲhⱼ, h₁ ≥ h₂ ≥ ⋯ ≥ 0, hⱼ → 0, ∫_E h₁ < ∞.  
(Důkaz zkoušen.)

<a id="k2-54"></a>
### k2-54 · Věta · Věta 3.28 (spojitost integrálu závislého na parametru)
*I = 4.5 (L4 S5 E5 Q4)*  

E ∈ 𝒜, a ∈ ℝⁿ, U otevřená ∋ a, f: U × E → ℝ:  
1. pro s.v. x ∈ E je t ↦ f(t, x) spojitá v a;  
2. pro všechna t je x ↦ f(t, x) měřitelná;  
3. existuje integrovatelná g s |f(t, x)| ≤ g(x) pro všechna t, x.  
Pak F(t) = ∫_E f(t, x) dμ(x) je definována na U a spojitá v a. (Důkaz zkoušen: Heine + Lebesgue.)

<a id="k2-55"></a>
### k2-55 · Věta · Věta 3.29 (derivace integrálu závislého na parametru)
*I = 4.7 (L4 S5 E5 Q5)*  

E ∈ 𝒜, I ⊂ ℝ otevřený omezený interval, f: I × E → ℝ:  
1. pro s.v. x má t ↦ f(t, x) vlastní derivaci na I;  
2. x ↦ f(t, x) měřitelná pro všechna t;  
3. |∂f/∂t(t, x)| ≤ g(x) s g integrovatelnou;  
4. pro nějaké t₀ je x ↦ f(t₀, x) integrovatelná.  
Pak F(t) = ∫_E f(t, x) dμ má vlastní derivaci na I a F′(t) = ∫_E ∂f/∂t(t, x) dμ(x).

<a id="k2-56"></a>
### k2-56 · Věta · Funkce Gamma (definice a Věta 3.30)
*I = 4.45 (L4 S4 E5 Q5)*  

Γ(s) = ∫₀^∞ e^{−x} x^{s−1} dx, s > 0.  
1. Γ(s) ∈ (0, ∞); 2. Γ(1) = 1, Γ(s + 1) = sΓ(s), Γ(n + 1) = n!;  
3. Γ ∈ C^k(0, ∞), Γ^(k)(s) = ∫ e^{−x}x^{s−1}(log x)^k dx;  
4. Γ je ryze konvexní (Γ″ > 0);  
5. lim_{s→0+} Γ = lim_{s→∞} Γ = +∞;  
6. Γ(1/2) = √π.  
(Důkaz zkoušen.)

<a id="k2-57"></a>
### k2-57 · Věta · Funkce Beta (definice a Věta 3.31)
*I = 3.95 (L3 S4 E5 Q4)*  

B(p, q) = ∫₀¹ x^{p−1}(1 − x)^{q−1} dx, p, q > 0.  
1. B ∈ (0, ∞); 2. pB(p, q + 1) = qB(p + 1, q);  
3. B(p, q) = ∫₀^∞ t^{p−1}/(1 + t)^{p+q} dt = 2∫₀^{π/2} (cos α)^{2p−1}(sin α)^{2q−1} dα;  
4. B(p, q) = Γ(p)Γ(q)/Γ(p + q) (symetrie);  
5. B ∈ C^k;  
6. pro s ∈ (0, 1): Γ(s)Γ(1 − s) = ∫₀^∞ t^{s−1}/(1 + t) dt = π / sin(πs).

<a id="k2-58"></a>
### k2-58 · Věta · Věta 3.32 (objem n-rozměrné koule) a Stirling
*I = 3.3 (L3 S3 E5 Q2)*  

λⁿ(B(0, R)) = π^{n/2} Rⁿ / Γ(1 + n/2). (Důkaz bude zkoušen.)  
Věta 3.33 (Stirlingův vzorec): lim_{s→∞} Γ(s + 1) / (√s (s/e)^s) = √(2π).  
Důsledek: λⁿ(B(0, 1)) → 0 pro n → ∞.

<a id="k2-59"></a>
### k2-59 · Definice · σ-konečnost, absolutní spojitost, hustota
*I = 4.2 (L4 S4 E4 Q5)*  

μ je σ-konečná, existují-li Aₙ s μ(Aₙ) < ∞ a ⋃ Aₙ = X.  
ν ≪ μ (ν absolutně spojitá vzhledem k μ): μ(E) = 0 ⇒ ν(E) = 0 pro všechna E ∈ 𝒜.  
Pro nezápornou měřitelnou f je ν(E) = ∫_E f dμ míra s hustotou f; f = dν/dμ (Radonova–Nikodýmova derivace).

<a id="k2-60"></a>
### k2-60 · Věta · Věta 3.34 (Radonova–Nikodýmova)
*I = 4.75 (L5 S4 E5 Q5)*  

Nechť μ a ν jsou σ-konečné míry na (X, 𝒜) a ν ≪ μ. Pak existuje právě jedna (až na modifikaci na množině μ-míry nula) μ-měřitelná f s  
ν(E) = ∫_E f dμ, E ∈ 𝒜, tj. f = dν/dμ.  
Je-li ν konečná, je f μ-integrovatelná.

<a id="k2-61"></a>
### k2-61 · Věta · Věta 3.35 (integrace vzhledem k hustotě)
*I = 4.2 (L4 S4 E4 Q5)*  

μ σ-konečná, ν konečná, ν ≪ μ, f = dν/dμ. Pak pro E ∈ 𝒜 a měřitelnou g:  
∫_E g dν = ∫_E g f dμ,  
má-li alespoň jedna strana smysl.

<a id="k2-62"></a>
### k2-62 · Pravda / nepravda · Bodová limita spojitých funkcí
*I = 3.3 (L3 S4 E4 Q2)*  
**Otázka:** Bodová limita spojitých fₙ na [0, 1] je spojitá.  
**Odpověď:** Nepravda  

fₙ(x) = xⁿ: limita je 0 na [0, 1) a 1 v bodě 1. Spojitost zachovává stejnoměrná konvergence (Věta 2.3), bodová ne.

<a id="k2-63"></a>
### k2-63 · Pravda / nepravda · Leviho věta bez monotonie
*I = 3.3 (L3 S4 E4 Q2)*  
**Otázka:** fⱼ ≥ 0 měřitelné, fⱼ → f bodově ⇒ ∫ fⱼ → ∫ f.  
**Odpověď:** Nepravda  

Bez monotonie (Levi) nebo majoranty (Lebesgue) neplatí: fⱼ = χ_(j, j+1) ≥ 0, fⱼ → 0, ∫ fⱼ = 1. Platí jen Fatouova nerovnost ∫ f ≤ liminf ∫ fⱼ (není v přednášce).

## Statistika (88)

<a id="st-01"></a>
### st-01 · Definice · Náhodný výběr, model, parametr
*I = 3.95 (L3 S5 E4 Q4)*  

Def 1.1: X₁, …, Xₙ nezávislé stejně rozdělené náhodné veličiny s distribuční funkcí F₀ = náhodný výběr z F₀; n = rozsah výběru.  
Def 1.2: model = předem stanovená množina rozdělení 𝓕, do níž patří neznámé F₀. Parametr θ₀ = t(F₀) (funkcionál).  
Neparametrický model: nelze popsat konečně mnoha parametry (např. všechna rozdělení s konečným rozptylem). Parametrický: hustoty f(x; θ), θ ∈ Θ ⊆ ℝᵏ.

<a id="st-02"></a>
### st-02 · Definice · Statistika, výběrový průměr a rozptyl
*I = 3.75 (L3 S5 E4 Q3)*  

Def 1.3: statistika = libovolná měřitelná funkce S(X) pozorování; je to náhodná veličina (vektor).  
Def 1.4: X̄ₙ = (1/n) Σ Xᵢ; Sₙ² = 1/(n − 1) Σ (Xᵢ − X̄ₙ)² (n ≥ 2).  
Výpočetně: Sₙ² = n/(n − 1) · ((1/n)Σ Xᵢ² − X̄ₙ²).

<a id="st-03"></a>
### st-03 · Věta · Věta 1.1 (vlastnosti průměru)
*I = 5.0 (L5 S5 E5 Q5)*  

Nechť var Xᵢ < ∞, μ = E Xᵢ, σ² = var Xᵢ. Pak  
(i) E X̄ₙ = μ, var X̄ₙ = σ²/n;  
(ii) X̄ₙ →ᴾ μ (zákon velkých čísel);  
(iii) √n(X̄ₙ − μ) →ᴰ N(0, σ²) (centrální limitní věta).  
Za normality navíc přesně X̄ₙ ∼ N(μ, σ²/n).

<a id="st-04"></a>
### st-04 · Věta · Věta 1.2 (vlastnosti výběrového rozptylu)
*I = 4.25 (L4 S4 E5 Q4)*  

V modelu L²:  
(i) Sₙ² →ᴾ σ²; (ii) E Sₙ² = σ²;  
(iii) v L⁴: √n(Sₙ² − σ²) →ᴰ N(0, σ⁴(γ₂ − 1)), γ₂ = špičatost;  
(iv) v L⁴: √n((X̄ₙ, Sₙ²) − (μ, σ²)) →ᴰ N₂(0, Σ), Σ = [[σ², σ³γ₁], [σ³γ₁, σ⁴(γ₂ − 1)]], γ₁ = šikmost.  
Rozptyl Sₙ² asymptoticky závisí na špičatosti; X̄ₙ a Sₙ² jsou asymptoticky nezávislé při nulové šikmosti.

<a id="st-05"></a>
### st-05 · Věta · Věta 1.3 (výběrový rozptyl za normality)
*I = 4.05 (L4 S4 E5 Q3)*  

Nechť Xᵢ ∼ N(μ, σ²). Pak  
(i) (n − 1)Sₙ²/σ² ∼ χ²_{n−1};  
(ii) X̄ₙ a Sₙ² jsou nezávislé (pro každé konečné n > 1).  
(Normální γ₂ = 3: tvrzení (i) je v souladu s Větou 1.2(iii), σ⁴(γ₂ − 1) = 2σ⁴.)

<a id="st-06"></a>
### st-06 · Věta · Věty 1.4 a 1.5 (T statistika)
*I = 4.5 (L4 S5 E5 Q4)*  

T = √n (X̄ₙ − μ)/Sₙ.  
Věta 1.4: pro libovolné rozdělení s konečným rozptylem T →ᴰ N(0, 1).  
Věta 1.5: pro výběr z N(μ, σ²) je přesně T ∼ t_{n−1}.  
(t_{n−1} → N(0, 1) pro n → ∞.)

<a id="st-07"></a>
### st-07 · Věta · Věta 1.6 (F statistika)
*I = 3.3 (L3 S4 E4 Q2)*  

X₁, …, Xₙ z N(μ_X, σ_X²) a Y₁, …, Yₘ z N(μ_Y, σ_Y²), vektory nezávislé. Pak  
(S_X²/σ_X²) / (S_Y²/σ_Y²) ∼ F_{n−1, m−1}.

<a id="st-08"></a>
### st-08 · Definice · Uspořádaný výběr, pořadí
*I = 3.5 (L3 S4 E4 Q3)*  

Spojité rozdělení, n ≥ 2 (P[Xᵢ = Xⱼ] = 0). X₍₁₎ < ⋯ < X₍ₙ₎: X₍ₖ₎ je k-tá pořádková statistika (X₍₁₎ minimum, X₍ₙ₎ maximum).  
Pořadí Rᵢ: Xᵢ = X₍Rᵢ₎; Rᵢ = Σⱼ I_{[0,∞)}(Xᵢ − Xⱼ).  
Hodnoty X₁, …, Xₙ jsou jednoznačně určeny pořádkovými statistikami a pořadími; X₍ₖ₎ ani Rᵢ nejsou nezávislé.

<a id="st-09"></a>
### st-09 · Věta · Věty 1.7–1.9 (rozdělení pořádkových statistik)
*I = 3.5 (L3 S4 E4 Q3)*  

1.7: sdružená hustota (X₍₁₎, …, X₍ₙ₎) je n! f(y₁)⋯f(yₙ) pro y₁ < ⋯ < yₙ, jinak 0.  
1.8: P(X₍ₖ₎ ≤ x) = Σ_{i=k}^n (n choose i) F(x)ⁱ(1 − F(x))^{n−i} = (1/B(k, n − k + 1)) ∫₀^{F(x)} t^{k−1}(1 − t)^{n−k} dt.  
1.9: hustota f₍ₖ₎(x) = n (n−1 choose k−1) f(x) F(x)^{k−1} (1 − F(x))^{n−k}.  
(Oprava: ve skriptu index sumy j místo i.)

<a id="st-10"></a>
### st-10 · Most · Pořádkové statistiky a rozdělení Beta
*I = 3.5 (L3 S4 E4 Q3)*  
**Otázka:** Jaké rozdělení má k-tá pořádková statistika z R(0, 1) a jak to souvisí s Kalkulem 2?  

X₍ₖ₎ ∼ B(k, n − k + 1): E X₍ₖ₎ = k/(n + 1), var X₍ₖ₎ = k(n − k + 1)/((n + 2)(n + 1)²).  
Pro obecné spojité F (ryze rostoucí): X₍ₖ₎ má stejné rozdělení jako F⁻¹(Z), Z ∼ B(k, n − k + 1).  
Normalizační konstanta je funkce Beta B(k, n − k + 1) = Γ(k)Γ(n − k + 1)/Γ(n + 1) z Kalkulu 2 (V3.31).

<a id="st-11"></a>
### st-11 · Věta · Věty 1.10 a 1.11 (rozdělení pořadí)
*I = 2.75 (L2 S3 E4 Q2)*  

1.10: (R₁, …, Rₙ) nabývá všech n! permutací, každé s pravděpodobností 1/n!.  
1.11: P[Rᵢ = k] = 1/n; P[Rᵢ = k, Rⱼ = m] = 1/(n(n−1)) (i ≠ j, k ≠ m);  
E Rᵢ = (n + 1)/2, var Rᵢ = (n² − 1)/12, cov(Rᵢ, Rⱼ) = −(n + 1)/12.

<a id="st-12"></a>
### st-12 · Definice · Odhad, nestrannost, konzistence
*I = 4.5 (L4 S5 E5 Q4)*  

Def 2.1: odhad θ_X = libovolná měřitelná funkce dat θ̂ₙ = Tₙ(X).  
Def 2.2: nestranný, je-li E θ̂ₙ = θ_X pro každé n; konzistentní, je-li θ̂ₙ →ᴾ θ_X.  
Nestrannost nezaručuje přibližování k θ_X; konzistence nic neříká o konečném n. Konzistentní, ale vychýlené odhady se běžně používají; nekonzistentní jsou nevhodné.

<a id="st-13"></a>
### st-13 · Pravda / nepravda · Odhad X₁
*I = 3.3 (L3 S4 E4 Q2)*  
**Otázka:** X₁ je nestranný i konzistentní odhad E Xᵢ.  
**Odpověď:** Nepravda  

Je nestranný (E X₁ = μ), ale není konzistentní – jeho rozdělení se s n nemění. Konzistentní i nestranný je X̄ₙ.

<a id="st-14"></a>
### st-14 · Co se pokazí? · Absurdní nestranný odhad
*I = 2.75 (L2 S3 E4 Q2)*  
**Otázka:** Proč nestrannost sama o sobě nestačí? (Po(λ), n = 1, odhad e^{−2λ})  

Jediný nestranný odhad e^{−2λ_X} z jednoho pozorování je θ̂ = (−1)^{X₁}, který nabývá jen hodnot ±1 – nikdy nepadne do (0, 1), kde e^{−2λ} leží.  
Podobně θ̂ₙ = 21.5 pro n ≤ 10¹⁰ a X̄ₙ jinak je konzistentní – konzistence nic neříká o konečném n.

<a id="st-15"></a>
### st-15 · Definice · Vychýlení a MSE, Věta 2.1
*I = 4.5 (L4 S5 E5 Q4)*  

Def 2.3: vychýlení = E(θ̂ₙ − θ_X).  
Def 2.4: MSE(θ̂ₙ) = E(θ̂ₙ − θ_X)^{⊗2} = var θ̂ₙ + [E(θ̂ₙ − θ_X)]^{⊗2} (rozptyl + vychýlení²).  
Věta 2.1: E θ̂ₙ → θ_X a var θ̂ₙ → 0 ⇒ θ̂ₙ je konzistentní.

<a id="st-16"></a>
### st-16 · Pravda / nepravda · Nestranný = nejmenší MSE?
*I = 3.7 (L3 S4 E4 Q4)*  
**Otázka:** Za normality je MSE(Sₙ²) < MSE(σ̂ₙ²).  
**Odpověď:** Nepravda  

Naopak: MSE(Sₙ²) > MSE(σ̂ₙ²). Malé vychýlení se vyplatí za menší rozptyl (bias–variance trade-off).

<a id="st-17"></a>
### st-17 · Definice · Intervalový odhad
*I = 4.5 (L4 S5 E5 Q4)*  

Def 2.5: B = Bₙ(X) je intervalový odhad θ_X o spolehlivosti 1 − α, je-li P[B ∋ θ_X] = 1 − α; přibližný (asymptotický), je-li P[B ∋ θ_X] → 1 − α.  
Interval je náhodný, parametr pevný. Oboustranný (C_L, C_U) obvykle s P[θ_X < C_L] = P[θ_X > C_U] = α/2; jednostranné (C_L, ∞), (−∞, C_U).  
Je-li ψ rostoucí, (ψ(C_L), ψ(C_U)) je interval pro ψ(θ_X).

<a id="st-18"></a>
### st-18 · Definice · Konstrukce intervalu přes pivotální statistiku
*I = 4.3 (L4 S5 E5 Q3)*  

1. Najdi φ(x, θ) prostou v θ tak, že Zₙ = φ(X, θ_X) má známé rozdělení F_Z (aspoň asymptoticky), nezávislé na θ_X a dalších neznámých parametrech – pivotální statistika; c_α = F_Z⁻¹(α).  
2. Invertuj: φ̄(x, ·) s φ(x, φ̄(x, z)) = z.  
3. P[c_{α/2} < Zₙ < c_{1−α/2}] = 1 − α ⇒ P[φ̄(X, c_{α/2}) < θ_X < φ̄(X, c_{1−α/2})] = 1 − α (φ̄ rostoucí v z).

<a id="st-19"></a>
### st-19 · Věta · Intervaly pro střední hodnotu
*I = 4.25 (L4 S4 E5 Q4)*  

Normální, σ² známé: X̄ₙ ∓ (σ/√n) u_{1−α/2}; jednostranné s u_{1−α}.  
Normální, σ² neznámé: X̄ₙ ∓ (Sₙ/√n) t_{n−1}(1 − α/2) – přesně 1 − α.  
Libovolné rozdělení s konečným rozptylem: tentýž interval má pokrytí → 1 − α (Věta 1.4, t_{n−1}(α) → u_α).  
Rozsah pro délku ≤ d (σ známé): n ≥ 4u²_{1−α/2} σ²/d².

<a id="st-20"></a>
### st-20 · Věta · Interval pro parametr alternativního rozdělení
*I = 3.75 (L3 S4 E5 Q3)*  

Alt(p): p̂ₙ = X̄ₙ, √n(p̂ₙ − p_X) →ᴰ N(0, p_X(1 − p_X)).  
Slutsky (√(p̂ₙ(1 − p̂ₙ)) →ᴾ √(p_X(1 − p_X))) ⇒ √n (p̂ₙ − p_X)/√(p̂ₙ(1 − p̂ₙ)) →ᴰ N(0, 1).  
Interval: p̂ₙ ∓ √(p̂ₙ(1 − p̂ₙ)/n) u_{1−α/2}, pokrytí → 1 − α.

<a id="st-21"></a>
### st-21 · Věta · Interval pro rozptyl a směrodatnou odchylku (normální)
*I = 3.75 (L3 S4 E5 Q3)*  

Pivot (n − 1)Sₙ²/σ_X² ∼ χ²_{n−1}:  
σ_X² ∈ ((n − 1)Sₙ²/χ²_{n−1}(1 − α/2), (n − 1)Sₙ²/χ²_{n−1}(α/2)) s pravděpodobností přesně 1 − α.  
Pro σ_X odmocnina krajních bodů (odmocnina je rostoucí).

<a id="st-22"></a>
### st-22 · Definice · Empirická distribuční funkce a Věta 3.1
*I = 4.5 (L4 S5 E5 Q4)*  

F̂ₙ(u) = (1/n) Σ I_{(−∞, u]}(Xᵢ) – neklesající, zprava spojitá, po částech konstantní, skoky v pozorováních.  
Věta 3.1: (i) nF̂ₙ(u) ∼ Bi(n, F_X(u)); (ii) E F̂ₙ(u) = F_X(u), var F̂ₙ(u) = F_X(u)(1 − F_X(u))/n;  
(iii) F̂ₙ(u) →ᴾ F_X(u); (iv) √n(F̂ₙ(u) − F_X(u)) →ᴰ N(0, F_X(u)(1 − F_X(u)));  
(v) sup_u |F̂ₙ(u) − F_X(u)| →ᴾ 0 (stejnoměrná konzistence).

<a id="st-23"></a>
### st-23 · Most · Empirické odhady jako LS integrál
*I = 4.0 (L4 S4 E4 Q4)*  
**Otázka:** Proč je X̄ₙ „empirickým odhadem“ střední hodnoty a jak to souvisí s Lebesgue–Stieltjesovým integrálem?  

E Xᵢ = ∫ x dF_X(x) (LS integrál z Kalkulu 2). Dosadíme F̂ₙ místo F_X: ∫ x dF̂ₙ(x) = (1/n) Σ ∫ x d I_{[Xᵢ,∞)}(x) = (1/n) Σ Xᵢ, protože I_{[Xᵢ,∞)} je distribuční funkce bodové míry v Xᵢ (skok 1 v Xᵢ, Fakt 3.23(ii)).  
Obecně θ̂ₙ = t(F̂ₙ) (plug-in): E h(X) ↦ (1/n)Σ h(Xᵢ), rozptyl ↦ σ̂ₙ², kvantil ↦ výběrový kvantil.

<a id="st-24"></a>
### st-24 · Definice · Empirické momenty, šikmost, špičatost
*I = 3.7 (L3 S4 E4 Q4)*  

Necentrální: μ̂′ₖ = (1/n) Σ Xᵢᵏ (nestranné, konzistentní). Centrální: μ̂ₖ = (1/n) Σ (Xᵢ − X̄ₙ)ᵏ (konzistentní, obecně ne nestranné).  
Empirický rozptyl σ̂ₙ² = (1/n)Σ(Xᵢ − X̄ₙ)²; Sₙ² = n/(n − 1) σ̂ₙ².  
Šikmost γ̂₁ = μ̂₃/(σ̂ₙ²)^{3/2}, špičatost γ̂₂ = μ̂₄/σ̂ₙ⁴ (konzistentní dle věty o spojité transformaci).

<a id="st-25"></a>
### st-25 · Definice · Výběrový kvantil
*I = 3.7 (L3 S4 E4 Q4)*  

F⁻¹_X(α) = inf{x : F_X(x) ≥ α}, u_X(α) = F⁻¹_X(α).  
Def 3.2: k_α = αn, je-li αn celé, jinak [αn] + 1; û_n(α) = X₍k_α₎.  
Medián: X₍(n+1)/2₎ pro n liché, X₍n/2₎ pro n sudé.  
Aspoň nα pozorování je ≤ û_n(α) a aspoň n(1 − α) je ≥ û_n(α). (Existuje aspoň 10 různých definic.)

<a id="st-26"></a>
### st-26 · Věta · Věta 3.2 (asymptotika výběrového kvantilu)
*I = 4.45 (L4 S4 E5 Q5)*  

Nechť α ∈ (0, 1), spojité rozdělení se spojitou F⁻¹_X a hustotou f_X spojitou a nenulovou v okolí u_X(α). Pak  
(i) û_n(α) je konzistentní odhad u_X(α);  
(ii) √n(û_n(α) − u_X(α)) →ᴰ N(0, V(α)), V(α) = α(1 − α)/f_X²(u_X(α)).  
V(α) se špatně odhaduje (chybí spolehlivý odhad hustoty).  
Lemma 3.3: Zᵢ ∼ Exp(1), U = Σ_{i≤k} Zᵢ, V = Σ_{i=k+1}^{n+1} Zᵢ ⇒ U/(U + V) ∼ B(k, n − k + 1).

<a id="st-27"></a>
### st-27 · Most · Kvantil a Value at Risk
*I = 3.65 (L3 S3 E4 Q5)*  
**Otázka:** Proč je odhad VaR na 1 % historickou simulací nepřesný, podle Věty 3.2?  

VaR je kvantil u_X(α). Asymptotický rozptyl α(1 − α)/(n f²(u_X(α))) je v chvostu velký, protože hustota f(u_X(α)) je tam malá. Pro α = 0.01 je navíc α(1 − α) malé, ale f² klesá rychleji – extrémní kvantily potřebují velmi mnoho dat.

<a id="st-28"></a>
### st-28 · Definice · Výběrová kovarianční matice a korelační koeficient
*I = 4.15 (L3 S5 E4 Q5)*  

Pro k-rozměrné Xᵢ: X̄ₙ = (1/n)Σ Xᵢ, Σ̂ₙ = 1/(n − 1) Σ (Xᵢ − X̄ₙ)^{⊗2}.  
T3.4: E|Xᵢⱼ| < ∞ ⇒ E X̄ₙ = μ, X̄ₙ →ᴾ μ; var Xᵢⱼ < ∞ ⇒ E Σ̂ₙ = Σ, Σ̂ₙ →ᴾ Σ. Σ̂ₙ je pozitivně semidefinitní.  
Def 3.3: ρ̂ⱼₘ = Sⱼₘ/(SⱼSₘ) = Σ(Xᵢⱼ − X̄ⱼ)(Xᵢₘ − X̄ₘ)/√(Σ(Xᵢⱼ − X̄ⱼ)² Σ(Xᵢₘ − X̄ₘ)²); −1 ≤ ρ̂ ≤ 1, konzistentní, ne nestranný.

<a id="st-29"></a>
### st-29 · Definice · Momentová metoda
*I = 3.75 (L3 S4 E5 Q3)*  

Parametrický model f(x; θ), θ ∈ Θ ⊆ ℝᵈ. d = 1: E Xᵢ = g(θ_X), g ryze monotónní ⇒ θ̂ₙ = g⁻¹(X̄ₙ).  
g⁻¹ spojitá ⇒ konzistentní; g⁻¹ se spojitou derivací ⇒ asymptoticky normální (Δ-metoda), rozptyl odhadneme V(θ̂ₙ).  
d = 2: řešíme (E Xᵢ, var Xᵢ) = g(θ) a dosadíme (X̄ₙ, Sₙ²) (pro asymptotiku potřeba E Xᵢ⁴ < ∞).  
Příklady: Po(λ): X̄ₙ; Geo(p): 1/(1 + X̄ₙ); R(0, θ): 2X̄ₙ; Γ(a, p): â = X̄ₙ/Sₙ², p̂ = X̄ₙ²/Sₙ²; R(θ₁, θ₂): X̄ₙ ∓ √(3Sₙ²).

<a id="st-30"></a>
### st-30 · Definice · Věrohodnost a maximálně věrohodný odhad
*I = 5.0 (L5 S5 E5 Q5)*  

Identifikovatelnost: θ₁ ≠ θ₂ ⇒ f(x|θ₁) ≠ f(x|θ₂).  
Def 3.4: Lₙ(θ) = ∏ f(Xᵢ|θ) (věrohodnost), θ̂ₙ = argmax_{θ∈Θ} Lₙ(θ) (MLE), ℓₙ(θ) = log Lₙ(θ) = Σ log f(Xᵢ|θ) (logaritmická věrohodnost; stejný argmax).  
Tvrzení 3.5: pro každé θ ≠ θ_X je P[ℓₙ(θ_X) > ℓₙ(θ)] → 1.

<a id="st-31"></a>
### st-31 · Definice · Skóre a Fisherova informace
*I = 4.8 (L5 S5 E5 Q4)*  

Def 3.5: skórová funkce U(θ|Xᵢ) = ∂/∂θ log f(Xᵢ|θ); skórová statistika Uₙ(θ|X) = Σ U(θ|Xᵢ).  
I(θ|Xᵢ) = −∂²/∂θ∂θᵀ log f(Xᵢ|θ); pozorovaná informace Iₙ(θ|X) = (1/n) Σ I(θ|Xᵢ); Fisherova informace I(θ) = E I(θ|Xᵢ).  
Věrohodnostní rovnice: Uₙ(θ̂ₙ|X) = 0. Iₙ(θ̂ₙ|X) > 0 ⇒ lokální maximum; Iₙ(θ|X) > 0 pro všechna θ ⇒ konkávní ℓₙ, globální maximum.

<a id="st-32"></a>
### st-32 · Definice · Podmínky regularity R1–R6 pro MLE
*I = 3.75 (L3 S4 E5 Q3)*  

R1: počet parametrů d je konstantní.  
R2: nosič S_θ = {x : f(x|θ) > 0} nezávisí na θ.  
R3: Θ je otevřená.  
R4: informační matice je konečná a pozitivně definitní v okolí θ_X.  
R5: f(x|θ) je aspoň dvakrát spojitě diferencovatelná v θ.  
R6: lze zaměnit derivaci a integrál, ∂/∂θ ∫ h(x, θ) dμ = ∫ ∂h/∂θ dμ, pro h = f(x|θ) a ∂f/∂θ.  
Z R6: ∫ ∂f/∂θ dμ = ∫ ∂²f/∂θ∂θᵀ dμ = 0.

<a id="st-33"></a>
### st-33 · Pravda / nepravda · R2 a rovnoměrné rozdělení
*I = 3.5 (L3 S4 E4 Q3)*  
**Otázka:** Pro R(0, θ) je MLE asymptoticky normální.  
**Odpověď:** Nepravda  

Nosič (0, θ) závisí na θ – podmínka R2 selhává. MLE je X₍ₙ₎ a konverguje rychlostí n, ne √n, a nemá normální limitu.

<a id="st-34"></a>
### st-34 · Věta · Věty 3.6 a 3.7 (konzistence MLE, vlastnosti skóre)
*I = 4.05 (L4 S4 E5 Q3)*  

Za R1–R6:  
3.6: existuje posloupnost řešení θ̂ₙ věrohodnostní rovnice s θ̂ₙ →ᴾ θ_X. (Je-li ℓₙ ryze konkávní, je řešení jediné; jinak může být více řešení a jen to nejbližší θ_X je konzistentní.)  
3.7: (i) E U(θ_X|Xᵢ) = 0, var U(θ_X|Xᵢ) = I(θ_X); (ii) (1/√n) Uₙ(θ_X|X) →ᴰ N_d(0, I(θ_X)).  
Fisherovu informaci lze tedy počítat jako −E druhé derivace, nebo jako rozptyl skóre.

<a id="st-35"></a>
### st-35 · Věta · Věta 3.8 (asymptotická normalita MLE)
*I = 5.0 (L5 S5 E5 Q5)*  

Za R1–R6 je pro MLE θ̂ₙ:  
√n(θ̂ₙ − θ_X) →ᴰ N_d(0, I⁻¹(θ_X)).  
Čím větší informace, tím přesnější odhad; asymptotický rozptyl je optimální – jiné odhady (např. momentové) nemohou mít menší.

<a id="st-36"></a>
### st-36 · Věta · Věty 3.9 a 3.10 (věrohodnostní poměr, transformace MLE)
*I = 4.25 (L4 S4 E5 Q4)*  

3.9: 2(ℓₙ(θ̂ₙ) − ℓₙ(θ_X)) →ᴰ χ²_d.  
3.10: q: Θ → ℝᵏ spojitě diferencovatelná, ν_X = q(θ_X), D(θ) = ∂q/∂θ. Pak ν̂ₙ = q(θ̂ₙ) je MLE ν_X a  
√n(ν̂ₙ − ν_X) →ᴰ N_k(0, D(θ_X) I⁻¹(θ_X) D(θ_X)ᵀ) (invariance MLE + Δ-metoda).

<a id="st-37"></a>
### st-37 · Věta · Příklady MLE
*I = 3.5 (L3 S3 E5 Q3)*  

Exp(λ): λ̂ = 1/X̄ₙ. Alt(p): p̂ = X̄ₙ. N(μ, σ²): μ̂ = X̄ₙ, σ̂² = (1/n)Σ(Xᵢ − X̄ₙ)² (vychýlený!).  
Γ(a, p): p̂ řeší log p̂ − Γ′(p̂)/Γ(p̂) = log(X̄ₙ / (∏Xᵢ)^{1/n}), â = p̂/X̄ₙ.  
f(x|θ) = θ(1 − x)^{θ−1} na (0, 1): θ̂ = −((1/n)Σ log(1 − Xᵢ))⁻¹, I(θ) = 1/θ², √n(θ̂ₙ − θ) →ᴰ N(0, θ²).

<a id="st-38"></a>
### st-38 · Stavba · Stavba asymptotické teorie MLE
*I = 5.0 (L5 S5 E5 Q5)*  
**Otázka:** Jak na sebe navazují výsledky o MLE od věrohodnosti k testům?  

1. Lₙ, ℓₙ; Tvrzení 3.5: ℓₙ(θ_X) > ℓₙ(θ) s pravděpodobností → 1 (Jensen/KL).  
2. Regularita R1–R6 (R6 = derivace pod integrálem) ⇒ E U = 0, var U = I (V3.7).  
3. CLT pro skóre: Uₙ/√n →ᴰ N(0, I).  
4. Taylor ℓₙ′ kolem θ_X ⇒ konzistence (V3.6) a √n(θ̂ₙ − θ_X) →ᴰ N(0, I⁻¹) (V3.8).  
5. Taylor 2. řádu ⇒ 2(ℓₙ(θ̂ₙ) − ℓₙ(θ_X)) →ᴰ χ²_d (V3.9); Δ-metoda ⇒ V3.10.  
6. Tři asymptotické testy: věrohodnostní poměr, Wald, Rao (V4.3, V4.5).

<a id="st-39"></a>
### st-39 · Definice · Hypotéza, alternativa, test
*I = 4.8 (L5 S5 E5 Q4)*  

Def 4.1: Θ₀, Θ₁ ⊂ Θ neprázdné disjunktní; H₀: θ_X ∈ Θ₀ (nulová hypotéza) proti H₁: θ_X ∈ Θ₁ (alternativa). Jednoduchá, obsahuje-li model právě jedno rozdělení splňující hypotézu, jinak složená.  
Def 4.2: test = testová statistika S(X) a kritický obor C; S(X) ∈ C ⇒ zamítáme H₀ ve prospěch H₁, jinak H₀ nelze zamítnout.  
Testy jsou ekvivalentní, dávají-li s pravděpodobností 1 totéž rozhodnutí.

<a id="st-40"></a>
### st-40 · Definice · Hladina, síla, nestranný test
*I = 4.8 (L5 S5 E5 Q4)*  

Def 4.3: test má hladinu α, je-li sup_{θ∈Θ₀} P_θ[S(X) ∈ C] = α (asymptoticky: → α).  
Def 4.4: síla proti alternativě θ ∈ Θ₁: β(θ) = P_θ[S(X) ∈ C].  
Def 4.5: test je (asymptoticky) nestranný, je-li β(θ) ≥ α pro každé θ ∈ Θ₁.  
Síla závisí na α, vzdálenosti alternativy od Θ₀, n a var Xᵢ.

<a id="st-41"></a>
### st-41 · Věta · z-test se známým rozptylem: síla a rozsah výběru
*I = 4.05 (L4 S4 E5 Q3)*  

Model N(μ, σ₀²), H₀: μ = μ₀. S(X) = √n (X̄ₙ − μ₀)/σ₀, C = (−∞, −u_{1−α/2}) ∪ (u_{1−α/2}, ∞).  
Síla proti μ₁ = μ₀ + δ, δ > 0: β(μ₁) ≈ 1 − Φ(u_{1−α/2} − √n δ/σ).  
Pro sílu aspoň β: n ≥ (u_{1−α/2} + u_β)² σ²/δ².

<a id="st-42"></a>
### st-42 · Pravda / nepravda · Nezamítnutí H₀
*I = 4.8 (L5 S5 E5 Q4)*  
**Otázka:** Test nezamítl H₀ ⇒ H₀ je prokázána.  
**Odpověď:** Nepravda  

Nezamítnutí jen znamená, že data nejsou dostatečně v rozporu s H₀. Pravděpodobnost chyby, když H₀ neplatí, není shora omezena a může být velká. H₀ lze vyvrátit, nikdy potvrdit – hypotéza a alternativa vystupují asymetricky.

<a id="st-43"></a>
### st-43 · Definice · p-hodnota
*I = 5.0 (L5 S5 E5 Q5)*  

Def 4.6: pro pozorovanou hodnotu sₓ a distribuční funkci F₀ testové statistiky za H₀:  
p = 1 − F₀(sₓ) (zamítáme pro velké S); p = F₀(sₓ) (pro malé S); p = 2 min(1 − F₀(sₓ), F₀(sₓ)) (oboustranně).  
Slovy: pravděpodobnost, že bychom za H₀ napozorovali data ve stejném nebo větším rozporu s H₀. Pro složenou H₀ se bere sup přes Θ₀.  
Tvrzení 4.1: zamítání pro p ≤ α dává test na hladině α.

<a id="st-44"></a>
### st-44 · Pravda / nepravda · Interpretace p-hodnoty
*I = 4.8 (L5 S5 E5 Q4)*  
**Otázka:** p-hodnota = pravděpodobnost, že H₀ platí.  
**Odpověď:** Nepravda  

Tato rozšířená představa je zcela mylná. p-hodnota je pravděpodobnost (za předpokladu H₀) dat stejně nebo více extrémních – podmíněno H₀, ne pravděpodobnost H₀. Měnit hladinu až po zjištění výsledku není legitimní.

<a id="st-45"></a>
### st-45 · Věta · Tvrzení 4.2 (dualita intervalů a testů)
*I = 4.25 (L4 S4 E5 Q4)*  

1. Je-li (C_L(X), C_U(X)) interval spolehlivosti 1 − α pro θ_X, pak test „zamítni H₀: θ_X = θ₀, právě když θ₀ ∉ (C_L, C_U)“ má hladinu α.  
2. Je-li dán test H₀: θ_X = θ na hladině α, pak množina B_X všech θ, pro něž se H₀ nezamítá, splňuje P[B_X ∋ θ_X] = 1 − α (je-li intervalem, jde o interval spolehlivosti).

<a id="st-46"></a>
### st-46 · Definice · Věrohodnostní poměr, Waldova a Raova statistika (jednoduchá H₀)
*I = 4.25 (L4 S4 E5 Q4)*  

H₀: θ_X = θ₀.  
λₙ = Lₙ(θ̂ₙ)/Lₙ(θ₀);  
Wₙ = n(θ̂ₙ − θ₀)ᵀ Î ₙ(θ̂ₙ)(θ̂ₙ − θ₀);  
Rₙ = (1/n) Uₙ(θ₀|X)ᵀ Î ₙ⁻¹(θ₀) Uₙ(θ₀|X).  
Î ₙ: konzistentní odhad Fisherovy informace (pozorovaná informace, výběrový rozptyl skóre, nebo I(θ)).  
LR potřebuje θ̂ₙ a ℓₙ; Wald θ̂ₙ a Î ₙ; Rao jen Uₙ a Î ₙ v θ₀ (bez θ̂ₙ).

<a id="st-47"></a>
### st-47 · Věta · Věta 4.3 (asymptotika tří testů)
*I = 4.25 (L4 S4 E5 Q4)*  

Za H₀: θ_X = θ₀ (a R1–R6):  
2 log λₙ = 2(ℓₙ(θ̂ₙ) − ℓₙ(θ₀)) →ᴰ χ²_d, Wₙ →ᴰ χ²_d, Rₙ →ᴰ χ²_d.  
Zamítáme, je-li statistika ≥ χ²_d(1 − α); všechny tři testy mají asymptoticky hladinu α a jsou asymptoticky ekvivalentní.  
V malých výběrech: nejvhodnější LR, méně skórový, nejméně Waldův. Test je nutno zvolit předem – počítat všechny tři a vybrat si porušuje hladinu.

<a id="st-48"></a>
### st-48 · Věta · Lemma 4.4 (inverze blokové matice)
*I = 3.25 (L3 S3 E4 Q3)*  

I = [[I_AA, I_AB], [I_BA, I_BB]] plné hodnosti ⇒  
I^{AA} = I_{AA.B}⁻¹, I^{BB} = I_{BB.A}⁻¹, I^{AB} = −I_{AA.B}⁻¹ I_AB I_BB⁻¹, I^{BA} = −I_{BB.A}⁻¹ I_BA I_AA⁻¹,  
kde I_{AA.B} = I_AA − I_AB I_BB⁻¹ I_BA, I_{BB.A} = I_BB − I_BA I_AA⁻¹ I_AB.  
Důsledek: I_{BB.A}⁻¹ ≥ I_BB⁻¹ – neznalost θ_A zvětšuje asymptotický rozptyl odhadu θ_B (rovnost, je-li I_BA = 0).

<a id="st-49"></a>
### st-49 · Věta · Složené hypotézy: Věta 4.5
*I = 4.25 (L4 S4 E5 Q4)*  

H₀*: θ_A = θ_A0 (prvních m složek), θ_B rušivé. θ̃ₙ = MLE v submodelu (θ̃_A = θ_A0, θ̃_B řeší U_Bn(θ_A0, θ̃_B) = 0).  
λₙ* = Lₙ(θ̂ₙ)/Lₙ(θ̃ₙ); Wₙ* = n(θ̂_An − θ_A0)ᵀ Î_{AA.B}(θ̂ₙ)(θ̂_An − θ_A0); Rₙ* = (1/n) Uₙ(θ̃ₙ)ᵀ Î ₙ⁻¹(θ̃ₙ) Uₙ(θ̃ₙ) = (1/n) U_An(θ̃ₙ)ᵀ Î^{AA}(θ̃ₙ) U_An(θ̃ₙ).  
Za H₀*: 2 log λₙ*, Wₙ*, Rₙ* →ᴰ χ²_m. Počet stupňů volnosti = počet testovaných parametrů.

<a id="st-50"></a>
### st-50 · Věta · Kolmogorovův–Smirnovův test (jednovýběrový)
*I = 3.75 (L3 S4 E5 Q3)*  

Model: všechna spojitá rozdělení. H₀: F_X = F₀ (F₀ plně specifikovaná, bez odhadnutých parametrů).  
Kₙ = sup_x |F̂ₙ(x) − F₀(x)| = max(Kₙ⁺, Kₙ⁻), Kₙ⁺ = max_i (i/n − F₀(X₍ᵢ₎)), Kₙ⁻ = max_i (F₀(X₍ᵢ₎) − (i − 1)/n) – rozdělení za H₀ nezávisí na F₀.  
T5.2: P[√n sup|F̂ₙ − F_X| ≤ y] → 1 − 2Σ_{k≥1} (−1)^{k+1} e^{−2k²y²}.  
Zamítáme pro √n Kₙ ≥ c_α, kde 2Σ (−1)^{k+1} e^{−2k²c_α²} = α.  
Výhoda: univerzalita; nevýhoda: malá síla proti specifickým porušením.

<a id="st-51"></a>
### st-51 · Věta · Jednovýběrový t-test a z-test
*I = 4.25 (L4 S4 E5 Q4)*  

H₀: μ_X = μ₀. Tₙ = √n (X̄ₙ − μ₀)/Sₙ; zamítáme pro |Tₙ| ≥ t_{n−1}(1 − α/2); p = 2(1 − F_{t_{n−1}}(|Tₙ|)).  
t-test: model N(μ, σ²), přesný.  
z-test: model L², táž statistika, asymptotický (Věta 1.4); s kvantilem t_{n−1} má lepší vlastnosti pro konečné n. V praxi obvykle stačí n ≥ 30.

<a id="st-52"></a>
### st-52 · Věta · Jednovýběrový znaménkový test
*I = 3.75 (L3 S4 E5 Q3)*  

Model: spojitá rozdělení; H₀: m_X = m₀ (medián). Yₙ = Σ I_{(0,∞)}(Xᵢ − m₀).  
Věta 5.3: Σ I(Xᵢ > m_X) ∼ Bi(n, 1/2); (1/√n)Σ(I(Xᵢ > m_X) − 1/2) →ᴰ N(0, 1/4).  
Přesný test: zamítni pro Yₙ ≤ c₁ₙ(α) nebo Yₙ ≥ c₂ₙ(α) (binomické kvantily, hladina nejvýše α).  
Asymptotický: |2Yₙ/√n − √n| ≥ u_{1−α/2}.

<a id="st-53"></a>
### st-53 · Věta · Jednovýběrový Wilcoxonův test (signed rank)
*I = 3.75 (L3 S4 E5 Q3)*  

Model: spojitá hustota symetrická kolem δ_X; H₀: δ_X = δ₀ (ekvivalentně medián, resp. střední hodnota je-li v L¹).  
W_S = Σ_{i∈I} Rᵢ: I = indexy s Zᵢ = Xᵢ − δ₀ > 0, Rᵢ = pořadí |Zᵢ| mezi |Z₁|, …, |Zₙ|.  
T5.4: E W_S = n(n + 1)/4, var W_S = n(n + 1)(2n + 1)/24, standardizovaná W_S →ᴰ N(0, 1).  
Zamítáme pro |W_S − n(n+1)/4| / √(n(n+1)(2n+1)/24) ≥ u_{1−α/2}.  
Silnější než znaménkový, ale hladinu dodržuje jen při symetrii.

<a id="st-54"></a>
### st-54 · Věta · Jednovýběrový χ² test na rozptyl
*I = 3.0 (L2 S3 E5 Q2)*  

Model N(μ, σ²); H₀: σ_X² = σ₀². Statistika (n − 1)Sₙ²/σ₀² ∼ χ²_{n−1} za H₀ (Věta 1.3).  
Zamítáme pro ≤ χ²_{n−1}(α/2) nebo ≥ χ²_{n−1}(1 − α/2); p = 2 min(1 − Fₙ(s), Fₙ(s)). Přesný, vyžaduje normalitu.

<a id="st-55"></a>
### st-55 · Definice · Párové testy
*I = 3.75 (L3 S4 E5 Q3)*  

Data (X₁, Y₁), …, (Xₙ, Yₙ), Xᵢ a Yᵢ nejsou nezávislé. Vezmeme rozdíly Zᵢ = Xᵢ − Yᵢ a použijeme jednovýběrový test.  
Pozor na interpretaci: E Zᵢ = 0 ⇔ E Xᵢ = E Yᵢ (párový t/z-test testuje rovnost středních hodnot). Nulový medián Zᵢ ale bez dalších předpokladů neznamená rovnost mediánů Xᵢ a Yᵢ; test rozptylu Zᵢ neříká nic o rozdílu rozdělení.  
Párový t-test (Zᵢ normální, přesný), párový z-test (Zᵢ ∈ L², asymptotický): Tₙ = √n (Z̄ₙ − d₀)/S_n^(Z).

<a id="st-56"></a>
### st-56 · Věta · Párový znaménkový a Wilcoxonův test
*I = 2.75 (L2 S3 E4 Q2)*  

Párový znaménkový: H₀: m_Z = 0 ⇔ P[Xᵢ ≤ Yᵢ] = P[Xᵢ ≥ Yᵢ] = 1/2; Yₙ = Σ I(Zᵢ > 0). Stačí vědět, zda je Xᵢ „lepší“ než Yᵢ, není nutné rozdíl vyčíslit.  
Párový Wilcoxon: Zᵢ s konečnou střední hodnotou a hustotou symetrickou kolem δ; testuje H₀: μ_X − μ_Y = δ₀ přes pořadí |Zᵢ − δ₀|.  
Pro rovnost středních hodnot je vhodnější párový z-test (nevyžaduje symetrii).

<a id="st-57"></a>
### st-57 · Definice · Dvě formulace dvouvýběrového problému
*I = 3.5 (L3 S4 E4 Q3)*  

1. Dva nezávislé výběry pevných rozsahů n, m.  
2. Jeden výběr (Zⱼ, Gⱼ), j = 1, …, N, Gⱼ ∼ Alt(p_G) určuje skupinu; n, m jsou binomické.  
Metody platí pro obě formulace. Asymptotika ve formulaci 1 vyžaduje n, m → ∞ a n/m → q ∈ (0, ∞).

<a id="st-58"></a>
### st-58 · Věta · Dvouvýběrový Kolmogorovův–Smirnovův test
*I = 2.95 (L2 S3 E4 Q3)*  

H₀: F_X = F_Y (spojitá rozdělení). K_{n,m} = sup_x |F̂_X(x) − F̂_Y(x)|.  
T6.1: P[√(mn/(n + m)) K_{n,m} ≤ x] → 1 − 2Σ (−1)^{k+1} e^{−2k²x²}.  
Zamítáme pro √(mn/(n + m)) K_{n,m} ≥ c_α (stejné c_α jako jednovýběrově).

<a id="st-59"></a>
### st-59 · Věta · Dvouvýběrový t-test
*I = 4.25 (L4 S4 E5 Q4)*  

Model: N(μ_X, σ²), N(μ_Y, σ²) – shodný rozptyl. H₀: μ_X = μ_Y + δ₀.  
S²_{n,m} = ((n − 1)S_X² + (m − 1)S_Y²)/(n + m − 2); T_{n,m} = √(mn/(n + m)) (X̄ₙ − Ȳₘ − δ₀)/S_{n,m}.  
Věta 6.2: T ∼ t_{n+m−2} (s μ_X − μ_Y místo δ₀). Zamítáme pro |T| ≥ t_{n+m−2}(1 − α/2).  
Interval: X̄ₙ − Ȳₘ ∓ S_{n,m} √(1/n + 1/m) t_{n+m−2}(1 − α/2).  
Bez normality platí přibližně; při různých rozptylech neplatí ani asymptoticky.

<a id="st-60"></a>
### st-60 · Věta · Dvouvýběrový z-test (Welch)
*I = 4.25 (L4 S4 E5 Q4)*  

Model: konečné rozptyly (různé povoleny). Z_{n,m} = (X̄ₙ − Ȳₘ − δ₀)/√(S_X²/n + S_Y²/m).  
Věta 6.3: Z →ᴰ N(0, 1) (s μ_X − μ_Y místo δ₀). Zamítáme pro |Z| ≥ u_{1−α/2}; interval X̄ₙ − Ȳₘ ∓ √(S_X²/n + S_Y²/m) u_{1−α/2}.  
Welchův test = tento test s kvantily t-rozdělení s upraveným počtem stupňů volnosti (standard v R, t.test).

<a id="st-61"></a>
### st-61 · Věta · Dvouvýběrový Wilcoxonův test a Mann–Whitney
*I = 3.75 (L3 S4 E5 Q3)*  

Model posunutí: F_X(x) = F_Y(x − δ). W_{n,m} = Σ_{i≤n} Rᵢ (pořadí Xᵢ ve spojeném výběru).  
T6.4: E W = n(m + n + 1)/2, var W = mn(m + n + 1)/12, asymptoticky normální.  
Mann–Whitney: W* = Σᵢ Σⱼ I{Xᵢ < Yⱼ}; T6.5: W + W* = mn + n(n + 1)/2; za H₀ E W* = nm/2, var W* = mn(m + n + 1)/12; testy jsou ekvivalentní.  
W*/nm je nestranný a konzistentní odhad P[Xᵢ < Yⱼ].

<a id="st-62"></a>
### st-62 · Pravda / nepravda · Co testuje dvouvýběrový Wilcoxon
*I = 3.75 (L3 S4 E5 Q3)*  
**Otázka:** Dvouvýběrový Wilcoxon testuje E X = E Y.  
**Odpověď:** Nepravda  

Mimo model posunutí testuje H₀*: P[Xᵢ < Yⱼ] = 1/2, což obecně není rovnost středních hodnot ani mediánů. Může zamítat při E X = E Y a nezamítat při E X ≠ E Y. Pro střední hodnoty je lepší z-test (Welch).

<a id="st-63"></a>
### st-63 · Věta · Dvouvýběrový F test na rozptyl
*I = 2.75 (L2 S3 E4 Q2)*  

Model: normální výběry; H₀: σ_X² = σ_Y². F_{n,m} = S_X²/S_Y² ∼ F_{n−1, m−1} za H₀ (Věta 1.6).  
Zamítáme pro ≤ F_{n−1,m−1}(α/2) nebo ≥ F_{n−1,m−1}(1 − α/2).  
Interval pro σ_X²/σ_Y²: (S_X²/S_Y²)/F(1 − α/2) až (S_X²/S_Y²)/F(α/2). Přesný, vyžaduje normalitu.

<a id="st-64"></a>
### st-64 · Věta · Binomické rozdělení: Věta 7.1, testy a intervaly
*I = 3.95 (L3 S4 E5 Q4)*  

p̂ₙ = Xₙ/n: (i) np̂ₙ ∼ Bi(n, p_X); (ii) nestranný, var = p_X(1 − p_X)/n; (iii) konzistentní; (iv) √n(p̂ₙ − p_X) →ᴰ N(0, p_X(1 − p_X)); (v) √n (p̂ₙ − p_X)/√(p̂ₙ(1 − p̂ₙ)) →ᴰ N(0, 1).  
Pozn.: P[Zₙ = ∞] > 0 a E|Zₙ| = ∞ pro každé n, přesto Zₙ →ᴰ N(0, 1).  
Asymptotický test: √n |p̂ₙ − p₀|/√(p̂ₙ(1 − p̂ₙ)) ≥ u_{1−α/2}. Přesný test přes binomické kvantily (hladina nejvýše α).

<a id="st-65"></a>
### st-65 · Věta · Šance a logit: Věta 7.2
*I = 4.15 (L3 S4 E5 Q5)*  

Šance p/(1 − p); log-šance θ_X = log(p_X/(1 − p_X)), inverze p = e^θ/(1 + e^θ).  
θ̂ₙ = log(p̂ₙ/(1 − p̂ₙ)) je konzistentní (ne nestranný).  
Věta 7.2: (i) √n(θ̂ₙ − θ_X) →ᴰ N(0, 1/p_X + 1/(1 − p_X)); (ii) √(Xₙ(n − Xₙ)/n)(θ̂ₙ − θ_X) →ᴰ N(0, 1).  
Dₙ = √(n/(Xₙ(n − Xₙ))): interval θ̂ₙ ∓ u_{1−α/2}Dₙ, zpětná transformace dá interval pro p_X uvnitř (0, 1); konvergence k normalitě je rychlejší než u p̂ₙ.

<a id="st-66"></a>
### st-66 · Definice · Multinomické rozdělení
*I = 3.5 (L3 S4 E4 Q3)*  

Def 7.1: X ∼ Mult_K(n, p_X), p_k > 0, Σ p_k = 1:  
P[X = x] = n!/(x₁!⋯x_K!) p₁^{x₁}⋯p_K^{x_K} pro Σ x_k = n, x_k ≥ 0.  
V7.3: součet n nezávislých Mult_K(1, p_X) je Mult_K(n, p_X).  
V7.4: X_k ∼ Bi(n, p_k); E X_k = np_k, var X_k = np_k(1 − p_k); cov(Xⱼ, X_k) = −npⱼp_k; var X = n(diag(p_X) − p_X^{⊗2}) – singulární, hodnost K − 1.

<a id="st-67"></a>
### st-67 · Věta · Věta 7.5 a χ² test dobré shody
*I = 4.05 (L4 S4 E5 Q3)*  

Zₙ = (1/√n) diag(√p_X)⁻¹(X − np_X) →ᴰ N_K(0, I_K − √p_X^{⊗2}) (idempotentní, hodnost K − 1);  
Zₙᵀ Zₙ = Σ (X_k − np_k)²/(np_k) →ᴰ χ²_{K−1}.  
Test H₀: p_X = p⁰: zamítni pro Σ (X_k − np_k⁰)²/(np_k⁰) ≥ χ²_{K−1}(1 − α).  
Orientačně potřeba np_k⁰ > 5 ve všech kategoriích. Pro K = 2 jde o čtverec testu pro binomický parametr.

<a id="st-68"></a>
### st-68 · Věta · Věta 7.6 (χ² test s odhadnutými parametry)
*I = 3.75 (L3 S4 E5 Q3)*  

Model F₀: X ∼ Mult_K(n, p(θ_X)), θ_X ∈ Θ ⊂ ℝᵈ, d < K, p(θ)ᵀ1 = 1, ṗ(θ) plné hodnosti d; θ̂ₙ MLE (řeší ṗ(θ̂)ᵀ D_θ̂⁻¹ X = 0).  
Σ (X_k − np_k(θ̂ₙ))²/(np_k(θ̂ₙ)) →ᴰ χ²_{K−d−1}.  
Za každý odhadnutý parametr se ztrácí jeden stupeň volnosti.  
Příklad: Hardy–Weinberg p(θ) = (θ², 2θ(1 − θ), (1 − θ)²), K = 3, d = 1 ⇒ χ²₁.

<a id="st-69"></a>
### st-69 · Věta · Dvě binomická rizika: rozdíl, relativní riziko, poměr šancí
*I = 4.45 (L4 S4 E5 Q5)*  

X₁ ∼ Bi(n, p₁), X₂ ∼ Bi(m, p₂) nezávislé.  
Rozdíl rizik d = p₁ − p₂: (d̂ − d)/√(p̂₁(1 − p̂₁)/n + p̂₂(1 − p̂₂)/m) →ᴰ N(0, 1).  
Relativní riziko r = p₁/p₂: (log r̂ − log r)/√((1 − p̂₁)/(np̂₁) + (1 − p̂₂)/(mp̂₂)) →ᴰ N(0, 1).  
Poměr šancí o = p₁(1 − p₂)/(p₂(1 − p₁)), V̂_o = 1/X₁ + 1/(n − X₁) + 1/X₂ + 1/(m − X₂): (log ô − log o)/√V̂_o →ᴰ N(0, 1).  
Rizika jsou totožná ⇔ d = 0 ⇔ r = 1 ⇔ o = 1.

<a id="st-70"></a>
### st-70 · Věta · Kontingenční tabulky: χ² test nezávislosti
*I = 4.25 (L4 S4 E5 Q4)*  

X ∈ {1, …, J}, Z ∈ {1, …, K}, n_{jk} četnosti, n ∼ Mult_{JK}(N, p).  
Nezávislost ⇔ p_{jk} = p_{j+}p_{+k} ⇔ p_{j(k)} = p_{j+} pro všechna j, k.  
MLE za H₀: p_{jk}(θ̂) = n_{j+}n_{+k}/N²; očekávané četnosti n_{j+}n_{+k}/N; d = J + K − 2 parametrů.  
χ² = Σⱼ Σ_k (n_{jk} − n_{j+}n_{+k}/N)²/(n_{j+}n_{+k}/N) →ᴰ χ²_{(J−1)(K−1)}.  
Zároveň test shody K multinomických výběrů. Pro 2 × 2 ekvivalentní testu d = 0, r = 1, o = 1; 2 × 2: ô = n₁₁n₂₂/(n₁₂n₂₁) (křížový poměr).

<a id="st-71"></a>
### st-71 · Věta · Analýza rozptylu (jednoduché třídění)
*I = 4.25 (L4 S4 E5 Q4)*  

Model: k nezávislých výběrů z N(μᵢ, σ²) (shodný rozptyl); H₀: μ₁ = ⋯ = μ_k.  
SS_C = ΣΣ(Yᵢⱼ − Ȳ₊₊)², SS_A = Σ nᵢ(Ȳᵢ₊ − Ȳ₊₊)², SS_e = ΣΣ(Yᵢⱼ − Ȳᵢ₊)²; Věta 9.1: SS_C = SS_A + SS_e.  
Věta 9.2: SS_e/σ² ∼ χ²_{n−k} vždy; za H₀ SS_A/σ² ∼ χ²_{k−1}, SS_C/σ² ∼ χ²_{n−1}, SS_A a SS_e nezávislé.  
F_A = (SS_A/(k − 1))/(SS_e/(n − k)) ∼ F_{k−1, n−k} za H₀ (V9.3); zamítáme pro F_A ≥ F_{k−1,n−k}(1 − α).  
Bez H₀: E SS_A/(k − 1) = σ² + Σ nᵢ(μᵢ − μ)²/(k − 1).

<a id="st-72"></a>
### st-72 · Co se pokazí? · Proč ne všechny dvojice t-testem?
*I = 4.25 (L4 S4 E5 Q4)*  
**Otázka:** Proč porovnání k skupin neděláme t-testy pro všechny dvojice na hladině α?  

Pravděpodobnost, že aspoň jeden z (k choose 2) testů zamítne platnou H₀, je mnohem větší než α (problém mnohonásobného testování). F test ANOVA drží hladinu α pro celou hypotézu.  
Věta 9.4: pro k = 2 je F_A = T² (ANOVA = dvouvýběrový t-test).

<a id="st-73"></a>
### st-73 · Věta · Test korelace: Věta 10.1 a Fisherova Z-transformace
*I = 4.15 (L3 S4 E5 Q5)*  

Dvourozměrné normální rozdělení.  
Věta 10.1: ρ = 0 ⇒ T_ρ = √(n − 2) ρ̂ₙ/√(1 − ρ̂ₙ²) ∼ t_{n−2}; test H₀: ρ = 0 (interval z ní nelze sestrojit).  
Tvrzení 10.2: √(n − 3)(arctgh ρ̂ₙ − arctgh ρ) →ᴰ N(0, 1), arctgh x = ½ log((1 + x)/(1 − x)).  
Test H₀: ρ = ρ₀ přes Zₙ = √(n − 3)(arctgh ρ̂ₙ − arctgh ρ₀); interval tgh(arctgh ρ̂ₙ ∓ u_{1−α/2}/√(n − 3)).

<a id="st-74"></a>
### st-74 · Most · Změnila se korelace mezi režimy?
*I = 3.4 (L3 S3 E3 Q5)*  
**Otázka:** Jak otestovat, zda se korelace akcií a dluhopisů liší mezi dvěma tržními režimy?  

Fisherova Z-transformace stabilizuje rozptyl: arctgh ρ̂ ≈ N(arctgh ρ, 1/(n − 3)) nezávisle na ρ. Pro dvě nezávislá období:  
Z = (arctgh ρ̂₁ − arctgh ρ̂₂)/√(1/(n₁ − 3) + 1/(n₂ − 3)) ≈ N(0, 1) za H₀: ρ₁ = ρ₂.  
Pozor: předpokládá normalitu a nezávislá pozorování – výnosy s volatility clustering to porušují, interval je pak příliš úzký.

<a id="st-75"></a>
### st-75 · Definice · Lineární regresní model
*I = 5.0 (L5 S5 E5 Q5)*  

Def 10.2: Yᵢ = β₁Xᵢ₁ + ⋯ + β_pXᵢ_p + εᵢ, εᵢ nezávislé, E εᵢ = 0, var εᵢ = σ²; maticově Y = Xβ + ε, var ε = σ²Iₙ, X (n × p) plné hodnosti p < n.  
Ekvivalentně E(Yᵢ|Xᵢ) = Xᵢᵀβ, var(Yᵢ|Xᵢ) = σ² (konstantní).  
Yᵢ odezva (závisle proměnná), složky Xᵢ regresory (prediktory, kovariáty); obvykle Xᵢ₁ = 1 (absolutní člen).  
Speciální případy: jen absolutní člen (náhodný výběr), dvě/k skupin (t-test/ANOVA), jednoduchá, kvadratická, po částech lineární/konstantní regrese.

<a id="st-76"></a>
### st-76 · Definice · Interpretace regresních koeficientů
*I = 4.45 (L4 S4 E5 Q5)*  

β₁ = E(Yᵢ | Xᵢ = 0).  
β₂ = E(Yᵢ | Xᵢ₂ = x + 1, ostatní pevné) − E(Yᵢ | Xᵢ₂ = x, ostatní pevné): efekt zvýšení Xᵢ₂ o jednotku při konstantních ostatních regresorech (očištěný od jejich vlivu).  
β₂ = 0 neznamená, že Xᵢ₂ nemá vliv – vliv může být zprostředkován ostatními regresory.  
Neplatí, jsou-li ostatní regresory funkcemi Xᵢ₂ (např. kvadratická regrese).

<a id="st-77"></a>
### st-77 · Věta · Metoda nejmenších čtverců
*I = 5.0 (L5 S5 E5 Q5)*  

β̂ = argmin_β Σ (Yᵢ − Xᵢᵀβ)² = argmin (Y − Xβ)ᵀ(Y − Xβ).  
Normální rovnice: (XᵀX)β̂ = XᵀY ⇒ β̂ = (XᵀX)⁻¹XᵀY (X plné hodnosti, funkce konvexní ⇒ globální minimum).  
Ŷ = Xβ̂ = HY, H = X(XᵀX)⁻¹Xᵀ (idempotentní, hodnost p); Iₙ − H idempotentní, hodnost n − p.  
Rezidua u = Y − Ŷ = (Iₙ − H)Y: E u = 0, var u = σ²(Iₙ − H) (závislá, různé rozptyly, singulární). SS_e = uᵀu.

<a id="st-78"></a>
### st-78 · Most · OLS je ortogonální projekce
*I = 5.0 (L5 S5 E5 Q5)*  
**Otázka:** Jak souvisí metoda nejmenších čtverců s Větou 25 z Kalkulu 3?  

Ŷ = HY je ortogonální projekce Y na uzavřený podprostor M = sloupcový prostor X v Hilbertově prostoru ℝⁿ: minimalizace ‖Y − Xβ‖ = hledání nejbližšího bodu (V25(ii)).  
Rezidua u = (I − H)Y ∈ M^⊥ ⇔ Xᵀu = 0 – to jsou přesně normální rovnice.  
‖Y‖² = ‖HY‖² + ‖(I − H)Y‖² (V25(iv)) je Pythagorova rovnost, z níž pochází rozklad součtů čtverců (SS_C = SS_A + SS_e v ANOVA).

<a id="st-79"></a>
### st-79 · Věta · Věta 10.3 (vlastnosti OLS)
*I = 4.25 (L4 S4 E5 Q4)*  

1. E β̂ = β (nestrannost).  
2. var β̂ = σ²(XᵀX)⁻¹.  
3. Jsou-li (Yᵢ, Xᵢ) i.i.d., je β̂ konzistentní a √n(β̂ − β) →ᴰ N_p(0, σ²(E XᵢXᵢᵀ)⁻¹).

<a id="st-80"></a>
### st-80 · Věta · Věty 10.4 a 10.5 (normální lineární model)
*I = 4.25 (L4 S4 E5 Q4)*  

ε ∼ Nₙ(0, σ²Iₙ):  
10.4: SS_e/σ² ∼ χ²_{n−p}; SS_e/(n − p) je nestranný konzistentní odhad σ² (i bez normality); interval pro σ²: (SS_e/χ²_{n−p}(1 − α/2), SS_e/χ²_{n−p}(α/2)); β̂ a SS_e jsou nezávislé.  
10.5: pro c ∈ ℝᵖ: (cᵀβ̂ − cᵀβ)/√(SS_e/(n − p) · cᵀ(XᵀX)⁻¹c) ∼ t_{n−p}.  
Test H₀: βⱼ = 0: Tⱼ = β̂ⱼ/√(SS_e/(n − p) vⱼ), vⱼ = j-tý diagonální prvek (XᵀX)⁻¹; interval β̂ⱼ ∓ t_{n−p}(1 − α/2)√(SS_e vⱼ/(n − p)).  
Dvouvýběrový t-test je speciální případ (Xᵢ₂ ∈ {0, 1}, c = (0, 1)ᵀ).

<a id="st-81"></a>
### st-81 · Věta · Věta 10.6 (F test vnořených modelů)
*I = 4.25 (L4 S4 E5 Q4)*  

X = (X_A | X_B), β_B ∈ ℝᵈ; H₀: β_B = 0. SS_h = reziduální součet čtverců v modelu jen s X_A (SS_e < SS_h).  
F = ((n − p)/d) · (SS_h − SS_e)/SS_e ∼ F_{d, n−p} za H₀.  
ANOVA F test je speciální případ (indikátory skupin, β_B = (β₂, …, β_k)). Klíčové pro výběr regresorů.

<a id="st-82"></a>
### st-82 · Stavba · Jedna regrese, mnoho testů
*I = 4.8 (L5 S5 E5 Q4)*  
**Otázka:** Které testy z předmětu jsou speciálními případy lineárního modelu?  

Model jen s absolutním členem: jednovýběrový t-test (β₁ = μ).  
Indikátor skupiny: dvouvýběrový t-test = t-test pro β₂ (V10.5).  
Indikátory k skupin: ANOVA F test = F test β₂ = ⋯ = β_k = 0 (V10.6), pro k = 2 F = T².  
Jednoduchá regrese: test β₂ = 0 ⇔ test korelace ρ = 0 (V10.1 plyne z V10.5).  
Společný základ: projekce (OLS), SS_e/σ² ∼ χ², nezávislost β̂ a SS_e.

<a id="st-83"></a>
### st-83 · Most · Nástroje asymptotiky (ze Souhrnu pravděpodobnosti)
*I = 4.75 (L5 S5 E4 Q5)*  
**Otázka:** Které tři nástroje se v předmětu opakovaně používají k odvození asymptotických rozdělení odhadů?  

Věta o spojité transformaci (P.7.3): Yₙ →ᴾ (→ᴰ) Y, g spojitá ⇒ g(Yₙ) →ᴾ (→ᴰ) g(Y).  
Sluckého věta (P.7.6): Yₙ →ᴰ Y, Zₙ →ᴾ c ⇒ Yₙ + Zₙ →ᴰ Y + c, ZₙYₙ →ᴰ cY.  
Δ-metoda (P.7.11): √n(Tₙ − θ) →ᴰ N(0, σ²), g diferencovatelná v θ ⇒ √n(g(Tₙ) − g(θ)) →ᴰ N(0, g′(θ)²σ²).  
Použití: interval pro binomický parametr, logit, relativní riziko, momentová metoda, transformace MLE.

<a id="st-84"></a>
### st-84 · Most · Centrální limitní věta a Fourierova transformace
*I = 4.75 (L5 S4 E5 Q5)*  
**Otázka:** Proč je CLT (Věta 1.1(iii)) tak důležitá a jak souvisí s Fourierovou transformací z Kalkulu 3?  

CLT dává asymptotickou normalitu průměru pro jakékoli rozdělení s konečným rozptylem – proto fungují z-testy, asymptotické intervaly i normalita MLE (CLT pro skóre).  
Důkaz přes charakteristické funkce φ(t) = E e^{itX} (Fourierova transformace rozdělení): charakteristická funkce standardizovaného průměru → e^{−t²/2} a gaussovka je pevný bod Fourierovy transformace (K3, Tvrzení u V45); jednoznačnost/inverze (V46) určí limitní rozdělení.

<a id="st-85"></a>
### st-85 · Most · Skóre má nulovou střední hodnotu – proč?
*I = 3.8 (L4 S4 E4 Q3)*  
**Otázka:** Odkud plyne E U(θ_X|Xᵢ) = 0 a co je k tomu potřeba z Kalkulu 2?  

E U = ∫ (∂f/∂θ)/f · f dμ = ∫ ∂f/∂θ dμ = ∂/∂θ ∫ f dμ = ∂/∂θ 1 = 0.  
Prohození derivace a integrálu je podmínka R6 – ověřuje se Větou 3.29 (derivace integrálu závislého na parametru, integrovatelná majoranta derivace). Opakováním dostaneme var U = I(θ).

<a id="st-86"></a>
### st-86 · Most · Věrohodnostní poměr a Radon–Nikodým
*I = 3.7 (L4 S3 E3 Q5)*  
**Otázka:** Jak souvisí hustota a věrohodnostní poměr s Radonovou–Nikodýmovou větou?  

Hustota f(x|θ) = dP_θ/dμ je Radonova–Nikodýmova derivace rozdělení vzhledem k dominující míře μ (Lebesgueova nebo počítací) – existuje díky P_θ ≪ μ (K2, V3.34).  
Věrohodnostní poměr f(x|θ₁)/f(x|θ₀) = dP_θ₁/dP_θ₀ (je-li P_θ₁ ≪ P_θ₀). Ve financích je stejný objekt dQ/dP – změna míry k rizikově neutrální míře (Girsanov).

<a id="st-87"></a>
### st-87 · Most · Proč MLE trefuje skutečný parametr
*I = 3.75 (L4 S4 E3 Q4)*  
**Otázka:** Proč platí Tvrzení 3.5 (ℓₙ(θ_X) > ℓₙ(θ) s pravděpodobností → 1)? Jakou roli hraje Jensen?  

(1/n)(ℓₙ(θ) − ℓₙ(θ_X)) →ᴾ E log(f(X|θ)/f(X|θ_X)) (zákon velkých čísel).  
Jensen pro konkávní log: E log(f(X|θ)/f(X|θ_X)) ≤ log E(f(X|θ)/f(X|θ_X)) = log 1 = 0, s rovností jen pro f(·|θ) = f(·|θ_X) (ostrá konkavita + identifikovatelnost). Tj. Kullback–Leiblerova divergence je kladná.

<a id="st-88"></a>
### st-88 · Most · Korelace v [−1, 1] je Cauchy–Schwarz
*I = 3.5 (L3 S4 E4 Q3)*  
**Otázka:** Proč je výběrový i populační korelační koeficient v [−1, 1]?  

cov(X, Y) = ⟨X − EX, Y − EY⟩ je skalární součin v L²(P) a |⟨x, y⟩| ≤ ‖x‖‖y‖ (Schwarz, K3) dává |cov| ≤ √(var X var Y).  
Pro výběrový koeficient totéž v ℝⁿ pro centrované vektory; ρ̂ = cos úhlu mezi nimi. |ρ| = 1 ⇔ lineární závislost.
