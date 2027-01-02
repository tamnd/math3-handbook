# Vietnamese terms: cross-volume audit

This file lists the concepts that the Vietnamese text translates in two or more ways across volumes. It gives a recommendation for each. Section 1 lists the cases that the same pull request fixes. Section 2 lists the cases that need a decision or a translator. Section 3 lists the differences that are correct and stay.

## Method

- The term of each concept comes from `concepts/*.yaml` (`term.vi` and `forms.vi`): 1382 concepts, 1372 with a Vietnamese term.
- The text comes from `i18n/vi/<volume>/` for the 19 translated volumes. Math, code and code spans are removed before the count. Words are counted as whole words, after Unicode NFC normalization.
- For each concept, the audit compares the English text of the translated chapters with the Vietnamese text of the same chapters. It flags a concept when the English text uses the term at least 3 times and the Vietnamese text never uses the registry term. It also counts known pairs of spelling and term variants in all volumes.
- A count such as "N2 24" means 24 uses in the Vietnamese text of N2. The counts are from main at the time of the audit.

## 1. Fixed in this pull request

The rule for a fix: the registry and almost all volumes agree on one form, and a few uses in one or two volumes differ. The fix changes the minority uses to the registry form. A2 and the school volumes (S1 to S23) are not changed, because their translators are at work on them.

| Concept | Registry term | Other form, before the fix | Fix |
|---|---|---|---|
| coordinates, origin (S8) | was "toạ độ", "gốc toạ độ" | all text: "tọa độ" (1610 uses in 14 volumes) | registry to "tọa độ", "gốc tọa độ" |
| lambda abstraction (F4) | was "trừu tượng hoá lambda" | all text: "hóa" (new tone placement) | registry to "trừu tượng hóa lambda" |
| eigenvalue (A1) | "trị riêng" (A1 682, A2 162) | "giá trị riêng": D1 7, N2 30, P1 5 | to "trị riêng" |
| logarithm (N1, "lôgarit tự nhiên") | "lôgarit" (N1 50, P1 13, S15, S17; figure labels) | "logarit": A1 6, D1 20, N1 1, N2 3, P1 4; "thang lôga": P1 9 | to "lôgarit" and "thang lôgarit" |
| cosine (N1, "hàm côsin") | "côsin" (N1 60, S23 41) | "cosin": A1 17, F1 1, N2 7, P1 5 | to "côsin" |
| hyperbola | "hypebol" (A1 11, N1 6, S15 3, S9 1; registry "hypebolic") | "hyperbol": N2 24 | to "hypebol" |
| metric (N3) | "mêtric" (N1, N2) | "không gian metric": N1 3 | to "không gian mêtric" |
| moment (P1) | "mômen" (237) | "mô-men": P1 1 | to "mômen" |
| modulus (S23) | "môđun" | "mô-đun" for the modulus of a complex number (A1 Ch8, 6) and of a generator (P1 Ch13, 5) | to "môđun" |
| trapezoidal rule (N1) | "công thức hình thang" (N1 24) | "quy tắc hình thang": N1 2, P1 3 | to "công thức hình thang" |
| closed curve (N2) | "đường cong đóng" (N2 77) | "đường cong kín": N2 3, F1 1 | to "đường cong đóng" |
| pigeonhole principle (F1) | "nguyên lý chuồng bồ câu" (D1 33, F1 16) | "nguyên lý Dirichlet": N1 2 | to "nguyên lý chuồng bồ câu" |

No fix changes a bold term or a figure label. The labels already use "lôgarit" and "hypebol".

## 2. Recommendations

### 2.1 "y" or "i" after a consonant

Most volumes write "y"; S15, S17 and some lower school volumes write "i".

| Word | "y" form | "i" form |
|---|---|---|
| định lý | 2275, all volumes | "định lí" 196: S15 41, S17 155 |
| lý do | 293 | "lí do" 131: S1, S2, S5, S6, S9, S15, S17 |
| ký hiệu | 549 | "kí hiệu" 99: S1, S2, S6, S9, S15, S17 |
| bất kỳ | 593 | "bất kì" 68: S1, S2, S5, S6, S9, S10, S15, S17 |
| others | lý thuyết, xử lý, chu kỳ, vật lý, hợp lý (20) | lí thuyết, xử lí, chu kì, vật lí, hợp lí (19) in S6, S15, S17 |

The registry has the same split: "định lí Bézout" and "định lí về nghiệm và nhân tử" (S17), but "định lý cơ bản của đại số" (S23). S17 writes "định lí cơ bản của đại số" 3 times.

Recommendation: use the "y" form in the whole handbook, because 92% of the text and almost all registry terms use it. The school translator respells S1, S2, S5, S6, S9, S10, S15 and S17 and the two S17 registry terms in one pull request, then runs `mhb check --lang vi`. Keep "tỉ" (tỉ số, hữu tỉ): all volumes already use it.

### 2.2 indicator

- D1 registry: "biến chỉ báo" (indicator variable). D1 uses it 23 times; P1 uses it once.
- F1 registry: "hàm chỉ thị" (indicator function). P1 uses it 40 times, F1 9, D1 6.
- P1 also writes "biến chỉ thị" 4 times.

Recommendation: use "biến chỉ thị", so that the variable and the function share one word. Change the D1 registry term, the bold term in D1 Ch15 and the 24 uses in D1 and P1 in one pull request.

### 2.3 number line

- S1 registry: "tia số". It is used in S1 48, S2 59, S3 5 and S6 24.
- "trục số" is used in S5 203, S6 107, S9 121, S10 158, S11 37, S17 27, S23 18 and in the university volumes.

The Vietnamese school books use the two words for two objects: "tia số" is the ray from 0 (grades 1 to 3), and "trục số" is the full line with negative numbers.

Recommendation: keep both. Add "trục số" to the registry as its own concept (home S10, where the negative numbers start). The school translator checks the 24 uses of "tia số" in S6, because S6 also uses "trục số" 107 times.

### 2.4 function: "hàm" or "hàm số"

- The school volumes write "hàm số", as the S17 registry does: "hàm số", "hàm số ngược", "đồ thị của hàm số".
- The university volumes write "hàm", as the F1 registry does: "hàm", "hàm ngược", "đồ thị".

This follows the Vietnamese books at each level.

Recommendation: keep the split. Add "hàm", "hàm ngược" and "đồ thị của hàm" as forms of the S17 concepts. Then a university volume that links them does not need the school word.

### 2.5 less than

- "bé hơn": S1 22, S2 38, S3 9, S5 15, S6 2 (S1 registry).
- "nhỏ hơn": 1328 uses in all volumes, including S2 27.

Recommendation: keep "bé hơn" up to S3, as the primary books do, and use "nhỏ hơn" from S5 on. S2 should use one word only ("bé hơn"). The S5 and S6 uses of "bé hơn" should become "nhỏ hơn".

### 2.6 slope

- "hệ số góc" (registry, S14): 688 uses.
- "độ dốc": S14 22, S11 9, S6 4, A1 3, D1 2, N1 2, N2 2.

In S6, S11 and S14, "độ dốc" is the everyday word "steepness", of a road, a ramp or a line. S14 uses it on purpose to lead to "hệ số góc" ("độ dốc là hệ số góc"). In A1, D1, N1 and N2 it is the slope of a line on a plot.

Recommendation: keep "độ dốc" for steepness as an everyday idea. Use "hệ số góc" when the text means the number $m$: the 9 uses in A1, D1, N1 and N2, and the S11 uses with a number, such as "cùng độ dốc $3$".

### 2.7 place value

- "giá trị theo hàng" (S1 registry): S1 4, S2 15.
- "giá trị theo vị trí": S6 34, S15 3 (including the S15 section title).

Recommendation: use the registry term. The school translator changes S6 and S15.

### 2.8 long division

- "phép chia nhiều chữ số" (S4 registry). There is no Vietnamese S4 yet.
- "phép chia dài": F1 7, S17 6, S10 5, S6 1, D1 1.

Recommendation: fix the term when the S4 terms are filled. If S4 keeps "phép chia nhiều chữ số", add "phép chia dài" as a form, because the later volumes divide polynomials and the word "nhiều chữ số" does not fit there.

### 2.9 constant term

- "hạng tử tự do" (S11 registry): S11 23, S15 37, S17 22.
- "hệ số tự do": D1 19, A1 4, S17 5, S23 6, A2 1.
- "số hạng tự do": A1 1, A2 2, S23 1.

Recommendation: use "hạng tử tự do" for the term $a_0$ and "hệ số tự do" only where the text means the number $a_0$ as a coefficient (as in D1, where a generating function has a constant coefficient). Change the 4 uses of "số hạng tự do" to "hạng tử tự do".

### 2.10 distributive law

- "tính chất phân phối" (S11 registry): 109 uses in the school volumes.
- "luật phân phối": F1 22, A1 3, A2 1, S15 2.

In F1 the law is a law of sets and of logic.

Recommendation: keep "luật phân phối" for sets and logic in F1, and use "tính chất phân phối" for numbers, polynomials and matrices (A1 3, A2 1, S15 2).

### 2.11 rational function

- "hàm phân thức" (S17 registry): S17 6.
- "hàm hữu tỉ": N1 27, A2 2, A1 1, N2 1; "hàm số hữu tỉ": S17 1.

Recommendation: keep "hàm phân thức" in S17, as in the school books, and add "hàm hữu tỉ" as a form for the university volumes. Change the one "hàm số hữu tỉ" in S17 to "hàm phân thức".

### 2.12 factor theorem

- "định lí về nghiệm và nhân tử" (S17 registry): S17 35.
- "định lý nhân tử": S23 7, A2 2.

Recommendation: S17 is the home, so S23 and A2 use the registry term. If the term is too long for S23, change the registry and S17 to "định lý nhân tử" in one pull request instead. Do not keep both.

### 2.13 row reduction

- "rút gọn hàng" (A1 registry): A1 21.
- "khử hàng": A2 3.

Recommendation: A2 uses the registry term.

### 2.14 average speed

- "vận tốc trung bình" (S9 registry): S9 60, N1 8, P1 2.
- "tốc độ trung bình": S11 4.

Recommendation: S11 uses the registry term.

### 2.15 linear equation

- "phương trình bậc nhất" (S11 registry): 135 uses in the school volumes.
- "phương trình tuyến tính": A1 42, N1 12, N2 4 and others.

A1 means an equation in $n$ unknowns. The school volumes mean one unknown.

Recommendation: keep both. If A1 defines the term, register it as an A1 concept with "phương trình tuyến tính".

### 2.16 product rule

The English term names two concepts:

- the counting rule, D1 registry "quy tắc nhân";
- the rule for the derivative of a product, "quy tắc tích" in N1 26 and N2 20, which has no concept of its own.

Recommendation: register the derivative rule as a concept homed in N1, with "quy tắc tích". No text change.

### 2.17 closed curve in S23

S23 writes "đường cong kín" 3 times. Recommendation: use the registry term "đường cong đóng".

### 2.18 cosine in A2

A2 writes "cosin" once. Recommendation: use "côsin" when the A2 translator next edits the chapter.

## 3. Differences that stay

- **irreducible.** P1 "xích tối giản" (Markov chains) and A2 "đa thức bất khả quy" are two concepts. The words follow the Vietnamese books of each field.
- **remainder.** "số dư" (division of integers and of polynomials) and "phần dư" (the residual of least squares in A1 and the remainder of Taylor in N1) are different concepts.
- **remainder theorem.** S17 "định lý Bézout" is the only use. F1 "định lý phần dư Trung Hoa" is the Chinese remainder theorem, a different theorem.
- **module of software.** "mô-đun Lean" in A1 Ch2 notes and P1 Ch12 notes is a software module, not the modulus. It keeps the hyphen.
- **lognormal.** P1 "phân phối lôga chuẩn" (8 uses) is the usual Vietnamese name. It stays.
- **maps onto.** "ánh xạ lên" in N2 (2) and A2 (7) is the verb "maps onto", not the noun "toàn ánh".
- **recursion.** N2 Ch11 "công thức truy hồi" names a recursion formula, not the registry concept "hệ thức truy hồi tuyến tính".
- **geometric series.** "chuỗi hình học" is used the same way in D1, N1, N2 and P1. Many Vietnamese books write "chuỗi cấp số nhân". A change would touch 81 uses and the N1 registry term; decide it in a separate pull request, if at all.

## 4. Status of the recommendations

The coordinator decided the open items in #826. These pull requests apply the decisions:

- 2.1 "y" spelling: #839 (S1), #843 (S2), #847 (S5), #849 (S6), #853 (S9), #854 (S10), #856 (S11), #862 (S15, with the registry term "ký hiệu khoa học") and #865 (S17, with the three "định lý" registry terms). S3, S23 and S14 had no "i" forms. All vi text and the registry now use "y". "sĩ" and "tỉ" stay.
- 2.2 indicator: #871 ("biến chỉ thị" in the registry, D1 and P1).
- 2.3 number line: #849 changes the 24 uses of "tia số" in S6 to "trục số". S1 to S3 keep "tia số". The new registry concept for "trục số" is still open.
- 2.5 less than: #843 (S2 "bé hơn") and #849 (S6 "nhỏ hơn"). S5 keeps "bé hơn", because the registry term proper-fraction is "phân số bé hơn 1".
- 2.7 place value: #849 (S6, with the label of s6-front-pictures) and #862 (S15).
- 2.9 constant term: #867 (S23). S17 changed in #844.
- 2.10 distributive law: #862 (S15). A1 and A2 are still open.
- 2.11 rational function: #865 (S17).
- 2.12 factor theorem: #867 (S23 uses the registry term).
- 2.13 row reduction and 2.18 cosine: #835 (A2).
- 2.14 average speed: #856 (S11). S11 keeps "tốc độ" for plain speed.
- 2.17 closed curve: #867 (S23).
- Still open: 2.4, 2.6, 2.8, 2.15 and 2.16 (registry forms and concepts, and "hệ số góc"), and the S14 terms, which the S14 translator applies as it translates.
- hyperbolic: the registry terms hyperbolic-sine, hyperbolic-cosine and hyperbolic-distance-disc, and their uses in N1, N5 and G3 (with the label of n5-conf-types), change from "hypebolic" to "hyperbolic", the form of every other registry term (G2, G3, N5). The hyperbola keeps "hypebol" (section 1).
- topology, topological: write "tôpô" as one word, never "tô pô". The registry terms in D.yaml (thứ tự tôpô, thuật toán sắp xếp tôpô, minor tôpô) and N.yaml (tính chất tôpô, đường cong sin của nhà tôpô, liên hợp tôpô, bắc cầu tôpô, trộn tôpô, tương đương tôpô địa phương, entropy tôpô), the chapter titles of D12 Ch6 and N10 Ch10, and all vi text use "tôpô". A new translation uses "tôpô" too.
- eigenvalue: write "trị riêng", never "giá trị riêng", in all volumes (section 1). The N.yaml terms are "bài toán trị riêng" (eigenvalue-problem) and "trị riêng cộng hưởng" (resonant eigenvalues). "giá trị riêng" stays only where it is not an eigenvalue: "giá trị riêng lẻ" (an individual value, S21, S22), "its own value" (F6 Ch4, P3 Ch4) and "separate values" (F4 Ch4).
- dominated and bounded convergence: the dominated convergence theorem is "định lý hội tụ bị trội" (short form "hội tụ bị trội"; the dominating function is "hàm trội"). The bounded convergence theorem (@cor:mct-bounded) is "định lý hội tụ bị chặn". Write "bị chặn đều" only where the English says "uniformly bounded".
- quadrature rules: write "công thức hình thang", "công thức Simpson" and "công thức trung điểm" (registry trapezoidal-rule, simpson-rule and midpoint-rule, each with a comment that it is a quadrature rule; S.yaml midpoint-formula, the coordinates of a midpoint, has the same vi words), never "quy tắc ...". This holds for the ODE methods too: "công thức trung điểm hiện/ẩn" for the explicit and implicit midpoint rule. "quy tắc" stays for other rules, as "quy tắc tích" and "quy tắc Leibniz".
- rate λ: the rate of a Poisson process, of its counting measure, of an exponential law and of a gamma law is "cường độ" (as "phân phối mũ với cường độ $\lambda$", "tham số cường độ"). The registry has no rate entry for the exponential law, so the coordinator chose one word for all of them; the registry records it as the P.yaml concept exponential-rate. "tốc độ" stays for the rate of convergence ("tốc độ $\frac{1}{\sqrt n}$"), an exponential rate of decay ("tốc độ mũ"), the rate function of large deviations ("hàm tốc độ"), the renewal rate $N_t/t$ in P3 Ch4, and speed.

## 5. Words outside the registry

Some words in the Vietnamese text are not concepts: the English does not define them in bold, so the registry has no entry for them. The translators chose a Vietnamese word for each. A later volume that uses the same English word uses the same Vietnamese word. When one of these words becomes a concept, its registry term is the word below.

### 5.1 Dynamical systems (N4, Chapters 9 to 12)

N4 chose these words. N10 and the other volumes on dynamical systems use them too.

| English | Vietnamese |
|---|---|
| sink, source (of a planar flow) | điểm hút, điểm đẩy |
| repelling focus | điểm tiêu đẩy |
| rest point | điểm nghỉ |
| stable subspace, unstable subspace | không gian con ổn định, không gian con không ổn định |
| subcritical, supercritical (bifurcation) | dưới tới hạn, trên tới hạn |
| adapted inner product | tích trong thích nghi |
| predator, prey | vật săn mồi, con mồi |
| host, parasite | vật chủ, ký sinh trùng |
| coexistence equilibrium | điểm cùng tồn tại |
| sublevel set | tập mức dưới |
| globally asymptotically stable | ổn định tiệm cận toàn cục |
| derivative along solutions | đạo hàm dọc theo các nghiệm |
| invariance principle (LaSalle) | nguyên lý bất biến LaSalle |
| Chetaev's theorem | định lý Chetaev |
| well, double well | giếng, giếng kép |
| strict local minimum | cực tiểu địa phương ngặt |
| strictly decreasing | giảm ngặt |
| negative definite, negative semidefinite | xác định âm, nửa xác định âm |
| leading minor | định thức con chính |
| damped pendulum, inverted pendulum | con lắc tắt dần, con lắc ngược |
| damped spring | lò xo có giảm chấn |
| figure eight | hình số tám |
| perturbed motion | chuyển động bị nhiễu |
| linear quadratic regulator | bộ điều chỉnh tuyến tính bậc hai |
| autonomous system | hệ ôtônôm |
| saddle-node (equilibrium) | điểm yên-nút |
| going over the top (pendulum) | quay qua đỉnh |
| Duffing oscillator | dao động tử Duffing |
| continuous angle, angle field | góc liên tục, trường góc |
| secant map | ánh xạ cát tuyến |
| complete elliptic integral of the first kind | tích phân eliptic đầy đủ loại một |
| piecewise smooth | trơn từng khúc |
| outward normal | pháp tuyến hướng ra ngoài |
| Poincaré-Bendixson theorem | định lý Poincaré-Bendixson |
| Dulac's criterion, Bendixson-Dulac criterion | tiêu chuẩn Dulac, tiêu chuẩn Bendixson-Dulac |
| half-orbit (positive, negative) | nửa quỹ đạo (dương, âm) |
| structural stability | ổn định cấu trúc |
| reversible system | hệ khả nghịch |
| flow box | hộp dòng |
| positive side, negative side (of a transversal) | phía dương, phía âm |
| punctured neighbourhood | lân cận thủng |
| return time | thời gian quay về |
| semistable (cycle) | nửa ổn định (chu trình nửa ổn định) |
| relaxation oscillation | dao động hồi phục |
| knee (of a cubic nullcline) | chỗ gập |
| glycolysis | đường phân |
| chaos, horseshoe | hỗn loạn, móng ngựa |
| forced oscillator | bộ dao động có ngoại lực |
| triode | đèn ba cực |
| fractional part | phần lẻ |

Two synonyms of concepts are registry forms: "quỹ đạo đóng" (closed orbit) for `periodic-orbit`, and "ánh xạ quay về" (return map) for `poincare-map`. "Equilibrium" is always "điểm cân bằng" (`equilibrium-point`), and a closed curve is always "đóng", never "kín".

### 5.2 Curves and surfaces (G3)

G3 chose these words. Later volumes on differential geometry use them too.

| English | Vietnamese |
|---|---|
| chart normal | pháp tuyến bản đồ |
| plate carrée (projection) | plate carrée (not translated) |
| spindle, bulge (surfaces of revolution of constant curvature) | mặt hình con suốt, mặt phình |
| spindle, barrel (shapes) | hình con suốt, hình thùng |
| cap (of a sphere) | chỏm cầu |
| zone (of a sphere) | đới |
| Weingarten equations | phương trình Weingarten |
| Weingarten map | ánh xạ Weingarten |
| normal section | thiết diện pháp tuyến |
| normal plane (of a surface, through the normal and a tangent direction) | mặt phẳng pháp |
| monkey saddle | mặt yên ngựa khỉ |
| conjugate diameters | đường kính liên hợp |
| ellipsoidal coordinate | tọa độ ellipsoid |
| immersed (surface) | dìm |
| focal set | tập tiêu |
| cotangent formula | công thức cotang |
| integral curvature | độ cong tích phân |
| mixed volume | thể tích hỗn hợp |
| polar solid angle | góc khối cực |
| edge curvature, corner curvature (Steiner) | độ cong cạnh, độ cong đỉnh |
| neck, bulge (of a surface) | chỗ thắt, chỗ phình |
| Voronoi cell | ô Voronoi |
| zero (of a vector field) | không điểm |
| mesh, triangle mesh | lưới, lưới tam giác |
| digon, geodesic digon | đa giác hai đỉnh, đa giác trắc địa hai đỉnh |
| truncated cube | khối lập phương cụt |
| applicable surfaces | các mặt áp được lên nhau |
| azimuthal equidistant map | bản đồ phương vị cách đều |
| cusp (of a curve) | điểm lùi |
| ends (of a minimal surface) | đầu |
| kink solution | nghiệm kink |
| short map | ánh xạ co ngắn |
| corrugation | nếp gợn |
| Article N (of Gauss's Disquisitiones) | Mục N |

The normal plane of a surface is "mặt phẳng pháp", the word of the registry concept normal-plane-of-curve (the plane normal to a curve). One word differs from a registry term on purpose: a triangle mesh is "lưới tam giác", while the registry concept mesh (of a partition, N1) is "đường kính". The quadrics follow #1778: ellipsoid, paraboloid, hyperboloid, catenoid and helicoid keep their international spelling.

### 5.3 Iteration, Galois theory and computability (N10, A5, F5)

The vi text of N10, A5 and F5 chose these words. The registry does not yet have the later concepts of these volumes. When a chapter makes one of them a concept, its registry term is the word below.

| English | Vietnamese |
|---|---|
| iterate (of a map) | lần lặp |
| preperiod | tiền chu kỳ |
| lap (of a piecewise monotone map) | khúc |
| corner (of a piecewise linear graph) | điểm gãy |
| multiplier (of a cycle) | nhân tử |
| factor (of a map) | thừa số |
| superattracting | siêu hút |
| $n$-cycle | chu trình $n$ điểm |
| suspension, section | phép treo, mặt cắt |
| lower tent | lều thấp |
| rotation number, translation number | số quay, số tịnh tiến |
| period-doubling bifurcation | rẽ nhánh nhân đôi chu kỳ |
| transitivity | tính bắc cầu |
| middle-thirds Cantor set | tập Cantor bỏ một phần ba ở giữa |
| mixing, Fatou set | tính trộn, tập Fatou |
| splitting field, fixed field | trường phân rã, trường cố định |
| Galois group, Galois extension, Galois correspondence | nhóm Galois, mở rộng Galois, tương ứng Galois |
| primitive element, primitive element theorem | phần tử nguyên thủy, định lý phần tử nguyên thủy |
| separability, normality | tính tách được, tính chuẩn tắc |
| cyclotomic extension | mở rộng chia đường tròn |
| solvable by radicals | giải được bằng căn thức |
| Kummer extension, Gauss period | mở rộng Kummer, chu kỳ Gauss |
| algebraic closure, transcendence degree | bao đóng đại số, bậc siêu việt |
| adjoin | ghép thêm |
| field isomorphism | đẳng cấu trường |
| Gaussian rationals | số hữu tỉ Gauss |
| tower law | công thức tháp |
| evaluation map (algebra) | ánh xạ lấy giá trị |
| computable, decidable, undecidable | tính được, quyết định được, không quyết định được |
| computably enumerable, listable | liệt kê được bằng thuật toán, liệt kê được |
| register machine | máy thanh ghi |
| primitive recursive | đệ quy nguyên thủy |
| partial function, partial recursive function | hàm bộ phận, hàm đệ quy bộ phận |
| λ-calculus, Church numeral | phép tính λ, số Church |
| Church-Turing thesis | luận đề Church-Turing |
| halting problem, halting set | bài toán dừng, tập dừng |
| universal program, universal machine | chương trình vạn năng, máy vạn năng |
| s-m-n theorem | định lý s-m-n |
| reduction (of one problem to another) | phép quy dẫn |
| Post correspondence problem | bài toán tương ứng Post |
| word problem for semigroups | bài toán từ cho nửa nhóm |
| validity (of a sentence) | tính hằng đúng |
| Rice's theorem, Rice-Shapiro theorem | định lý Rice, định lý Rice-Shapiro |
| Kleene's recursion theorem | định lý đệ quy Kleene |
| representability | tính biểu diễn được |
| arithmetical hierarchy, jump | phân cấp số học, bước nhảy |
| oracle | lời sấm |
| creative set, simple set | tập sáng tạo, tập đơn giản |
| priority method | phương pháp ưu tiên |
| Kolmogorov complexity (plain, prefix-free) | độ phức tạp Kolmogorov (thường, không tiền tố) |
| Diophantine set | tập Diophantus |
| Hilbert's tenth problem | bài toán thứ mười của Hilbert |
| least-number operator, Kleene's predicate | toán tử số nhỏ nhất, vị từ Kleene |
| trace (of a run), configuration | vết chạy, cấu hình |
| simulator | trình mô phỏng |

The evaluation map is "ánh xạ lấy giá trị" and evaluation is "phép lấy giá trị" in every volume, for a map on a function space (the registry concept evaluation-map of G1) and for $f \mapsto f(\alpha)$ in algebra. "Định giá" is a valuation only. One of these differs from a registry term on purpose. The registry concept recursion-theorem (F1) is "định lý đệ quy"; the theorem of Kleene is "định lý đệ quy Kleene".

### 5.4 Manifolds (G4)

G4 Chapter 1 chose these words. They are not registry concepts.

| English | Vietnamese |
|---|---|
| angle chart | bản đồ góc |
| graph chart | bản đồ đồ thị |
| Cayley chart, Cayley transform | bản đồ Cayley, phép biến đổi Cayley |
| chart lemma | bổ đề bản đồ |
| solid torus | xuyến đặc |
| manifold with corners | đa tạp có góc |
| skew-symmetric (matrix), skew part | (ma trận) phản đối xứng, phần phản đối xứng |
| groupoid | grupoit (registry, F6) |
| belt trick | “mẹo thắt lưng” |
| n-fold extended manifold (Riemann) | đa tạp mở rộng n lần |
| instance (Lean) | thể hiện |

G4 Chapter 2 chose these words. They are not registry concepts.

| English | Vietnamese |
|---|---|
| local representative (of a map) | biểu diễn địa phương |
| natural chart (of the tangent bundle) | bản đồ tự nhiên |
| fibre | thớ |
| zero section | lát cắt không |
| pushforward | ánh xạ đẩy tới |
| antipodal map | ánh xạ xuyên tâm đối (as the registry "điểm xuyên tâm đối") |
| exotic sphere | mặt cầu lạ |
| homotopy sphere | mặt cầu đồng luân |
| homotopy equivalent | tương đương đồng luân |
| plumbing (to plumb) | dán ống |
| germ (of functions) | mầm hàm |
| rulings (of a cylinder) | đường sinh |
| central difference | sai phân trung tâm |
| Leibniz rule, product rule | quy tắc Leibniz, quy tắc tích |
| Hadamard's lemma | bổ đề Hadamard |
| height function | hàm độ cao |
| model with corners (Mathlib) | mô hình có góc |

G4 Chapter 3 chose these words. They are not registry concepts.

| English | Vietnamese |
|---|---|
| inclusion (map) | phép bao hàm |
| normal form (of a map of constant rank) | dạng chuẩn |
| self-crossing | điểm tự cắt |
| linked (circles) | móc vào nhau |
| level curve | đường mức |
| locally closed | đóng địa phương |
| regular submanifold | đa tạp con chính quy |
| topological embedding | phép nhúng tôpô |
| hyperboloid of one sheet, of two sheets | hyperboloid một tầng, hai tầng |
| numerical rank | hạng số |
| tolerance | ngưỡng sai số |
| stereographic projection | phép chiếu nổi |
| circle of latitude | vĩ tuyến |
| ambient space | không gian bao quanh |
| open map | ánh xạ mở |

G4 Chapter 4 chose these words. The registry gives hàm bướu, phân hoạch đơn vị trơn, hàm vét cạn, độ đo không trong đa tạp, định lý Sard, định lý nhúng Whitney, đồng luân trơn, hoành, bậc modulo 2, phép co rút, định lý điểm bất động Brouwer and phép tam giác phân đa tạp.

| English | Vietnamese |
|---|---|
| subordinate to (a cover) | phụ thuộc (một phủ), as in G1 |
| locally finite open refinement | phủ mịn hơn mở hữu hạn địa phương |
| smooth step, flat function | hàm bậc thang trơn, hàm phẳng |
| cut-off function | hàm cắt |
| compact exhaustion | dãy vét cạn compact |
| zero set, sublevel set | tập không điểm, tập mức dưới |
| long line | đường thẳng dài |
| Whitney immersion theorem, Whitney approximation theorem | định lý dìm Whitney, định lý xấp xỉ Whitney |
| transversality | tính hoành |
| parity, signed count | tính chẵn lẻ, số đếm có dấu |
| smooth retract (noun) | co rút trơn |
| antipodal map | ánh xạ xuyên tâm đối (as the registry "điểm xuyên tâm đối") |
| trefoil, crossing (of a knot projection) | nút ba lá, điểm bắt chéo |
| Whitney trick, double point | thủ thuật Whitney, điểm kép |
| simplicial approximation | xấp xỉ đơn hình |
| smooth Urysohn lemma | bổ đề Urysohn trơn |
| preimage (a point of $F^{-1}(y)$) | nghịch ảnh, for a point and for the set |

G4 Chapter 5 chose these words. The registry gives trường vectơ trên đa tạp, đường cong tích phân, dòng Kronecker, dòng của trường vectơ, trường vectơ đầy đủ, nhóm một tham số các vi phôi, liên hệ $F$, đẩy tiến của trường vectơ, móc Lie, đồng nhất thức Jacobi and hộp dòng. The registry "đẩy tiến" (of a vector field) differs from "ánh xạ đẩy tới" (the map $dF$) of G4 Chapter 2.

| English | Vietnamese |
|---|---|
| rotation field, constant field, coordinate field | trường quay, trường hằng, trường tọa độ |
| nowhere zero | không triệt tiêu tại điểm nào |
| odd sphere, even sphere | mặt cầu lẻ chiều, mặt cầu chẵn chiều |
| derivation (of $C^\infty(M)$) | phép lấy đạo hàm |
| local flow, fundamental theorem on flows | dòng địa phương, định lý cơ bản về dòng |
| uniform time, escape lemma | thời gian đều, bổ đề thoát |
| gap (of four flows), leg (of the path) | độ hở, chặng |
| second order defect | sai lệch cấp hai |
| group law | luật nhóm |
| infinitesimal transformation | phép biến đổi vô cùng bé |
| structure constants | hằng số cấu trúc |
| canonical form, straightening theorem | dạng chính tắc, định lý nắn thẳng |
| source, sink, saddle, centre (of a planar field) | điểm đẩy, điểm hút, điểm yên ngựa, tâm, as in N4 and N10 |
| isolated zero | không điểm cô lập |
| Hartman-Grobman theorem | định lý Hartman-Grobman |

G4 Chapter 6 chose these words. The registry gives phân thớ vectơ, tầm thường hóa địa phương, hàm chuyển, điều kiện đối chu trình, đồng cấu phân thớ, lát cắt của phân thớ, khung địa phương, phân thớ tầm thường, khả song, tổng Whitney, phân thớ kéo lùi, phân thớ pháp, lân cận ống, phân thớ tự nhiên (tautological bundle; it was phân thớ chính tắc until G6 Chapter 5, which needs that name for the canonical bundle) and hàm dán. The registry "phân thớ pháp" also replaces "phân thớ pháp tuyến" in the G4 front matter; "pháp tuyến" stays only for normal vectors and normal lines.

| English | Vietnamese |
|---|---|
| base (space), total space | không gian đáy, không gian toàn phần |
| line bundle, rank | phân thớ đường, hạng |
| global frame, global trivialization | khung toàn cục, tầm thường hóa toàn cục |
| dual bundle, Hom bundle, tensor bundle | phân thớ đối ngẫu, phân thớ Hom, phân thớ tensor |
| subbundle, sphere bundle, coordinate bundle | phân thớ con, phân thớ cầu, phân thớ tọa độ |
| bundle metric | mêtric phân thớ |
| zero section | lát cắt không |
| stably trivial | tầm thường ổn định |
| loop (of matrices), constant loop | vòng (ma trận), vòng hằng |
| cylinder, core circle | mặt trụ, đường tròn lõi |
| stereographic charts | bản đồ chiếu nổi, as in G4 Chapter 1 |
| imaginary quaternions, octonions | quaternion thuần ảo, octonion |
| characteristic map, characteristic class | ánh xạ đặc trưng, lớp đặc trưng |
| sign product | tích dấu |

G4 Chapter 7 chose these words. The registry gives trường đối vectơ, tensor hiệp biến, phân thớ tensor, trường tensor, mêtric Riemann, đa tạp Riemann, mêtric cảm sinh, mêtric tròn, khoảng cách Riemann, phép đẳng cự giữa các đa tạp Riemann, các đẳng cấu nhạc, gradient trên đa tạp Riemann, đạo hàm Lie and trường Killing. The vi text writes "tensor" and "gradient", never "tenxơ" or "građien".

| English | Vietnamese |
|---|---|
| tensor power, symmetric product | lũy thừa tensor, tích đối xứng |
| order (of a tensor), argument (of a tensor) | cấp, đối số |
| raise an index, lower an index | nâng chỉ số, hạ chỉ số |
| the signs flat, sharp | dấu giáng $\flat$, dấu thăng $\sharp$ |
| derivation rule | quy tắc Leibniz |
| stereographic chart, round sphere | bản đồ chiếu nổi, mặt cầu tròn |
| torus of revolution, flat torus, flat metric | mặt xuyến tròn xoay, xuyến dẹt, mêtric dẹt (as in G3) |
| line element | phần tử độ dài |
| antisymmetric | phản đối xứng |
| glued metric, bundle metric | mêtric dán, mêtric phân thớ |
| bi-invariant | song bất biến |
| scaling field, rotation field, radial field | trường co giãn, trường quay, trường xuyên tâm |
| Killing equation, Killing algebra | phương trình Killing, đại số Killing |
| angle form, angle chart | dạng góc, bản đồ góc |
| admissible curve, polygon (inscribed) | đường cong chấp nhận được, đường gấp khúc |
| infinitesimal motion | chuyển động vô cùng bé |
| curvature tensor, Levi-Civita connection | tensor độ cong, liên thông Levi-Civita |
| has no closed form (an integral) | không có công thức tường minh |

G4 Chapter 8 chose these words. The registry gives tensor thay phiên, phép nhân trong, dạng vi phân trên đa tạp, kéo lùi của một dạng, đạo hàm ngoài trên đa tạp, công thức Cartan and 1-dạng chính tắc. This chapter changed four registry labels in concepts/G.yaml: alternating tensor "tenxơ thay phiên" to "tensor thay phiên", interior product "tích trong" to "phép nhân trong" (so that "tích trong" stays the inner product), pullback of a form "kéo lùi của dạng bởi ánh xạ trơn" to "kéo lùi của một dạng", and tautological one-form "1-dạng tự nhiên" to "1-dạng chính tắc" (the old word stays as a form).

| English | Vietnamese |
|---|---|
| antiderivation, derivation (of forms) | phản đạo hàm, đạo hàm |
| top power, bit mask | lũy thừa cao nhất, mặt nạ bit |
| minor, signed area, cross product | định thức con, diện tích có dấu, tích có hướng |
| gradient, curl, divergence | gradient, rot, độ phân kỳ (as in N2) |
| work form, flux form | dạng công, dạng thông lượng |
| bump function, local operator, locality | hàm bướu, toán tử địa phương, tính địa phương |
| antipodal map | ánh xạ xuyên tâm đối (as the registry "điểm xuyên tâm đối") |
| closed loop, line integral, primitive, obstruction | vòng kín, tích phân đường, nguyên hàm, vật cản |
| cone operator | toán tử nón |
| homogeneous Maxwell equations | các phương trình Maxwell thuần nhất |
| magnetic monopole, displacement current | đơn cực từ, dòng điện dịch |
| gauge freedom, scalar potential | tự do chuẩn, thế vô hướng |
| Minkowski metric | mêtric Minkowski |
| separatrix | đường phân lưu (as in N10) |
| canonical chart, canonical coordinates | bản đồ chính tắc, tọa độ chính tắc |
| Liouville volume form, Hamiltonian field | dạng thể tích Liouville, trường Hamilton |
| problem of Pfaff, derived expression | bài toán Pfaff, biểu thức dẫn xuất |
| integral invariants, exterior calculus | bất biến tích phân, phép tính ngoài |

G4 Chapter 9 (orientation, integration and Stokes's theorem) chose these words. The registry gives định hướng của không gian vectơ, định hướng của đa tạp, đa tạp định hướng được, tập bản đồ định hướng, dạng thể tích, bảo toàn định hướng, phủ kép định hướng, định hướng biên, định lý tách Jordan-Brouwer, tích phân của dạng vi phân, định lý Stokes trên đa tạp, dạng thể tích Riemann, độ phân kỳ trên đa tạp Riemann, toán tử Laplace-Beltrami, định lý divergence and rot (curl).

| English | Vietnamese |
|---|---|
| orientation reversing, opposite orientation | đảo ngược định hướng, định hướng ngược |
| positive / negative chart | bản đồ dương / âm |
| boundary chart, interior chart | bản đồ biên, bản đồ phần trong |
| edge (of a surface, of a Möbius band) | bờ (boundary stays biên) |
| well defined | xác định tốt (as in G4 Chapters 1 to 8) |
| outward / inward | hướng ra ngoài / hướng vào trong |
| count modulo $2$, degree modulo $2$ | phép đếm modulo $2$, bậc modulo $2$ |
| slice chart, regular value | bản đồ lát cắt, giá trị chính quy |
| Klein bottle | chai Klein |
| manifold with corners | đa tạp có góc |
| retraction (onto the boundary) | phép co rút |
| the dictionary (forms and vector calculus) | bảng đối chiếu |
| quadrature rule, Gauss-Legendre rule | công thức cầu phương, công thức Gauss-Legendre |
| bi-invariant metric | mêtric bất biến hai phía |
| connection form, curvature form | dạng liên thông, dạng độ cong |
| boundary component | thành phần biên |
| cap (of a sphere) | chỏm cầu |
| cardioid | đường hình tim |

G4 Chapter 10 (de Rham cohomology) chose these words. The registry gives đối đồng điều de Rham, lớp đối đồng điều, ánh xạ cảm sinh, toán tử đồng luân, tính bất biến đồng luân, dãy Mayer-Vietoris, số Betti, đặc trưng Euler của đa tạp, bậc của ánh xạ trơn, định lý quả cầu lông cho mặt cầu chẵn chiều, phủ tốt, định lý de Rham and đối ngẫu Poincaré.

| English | Vietnamese |
|---|---|
| cohomologous | đối đồng điều với nhau |
| de Rham group | nhóm de Rham |
| exact sequence, long exact sequence, connecting map | dãy khớp, dãy khớp dài, đồng cấu nối |
| lift (noun, an element), lift (of a circle map) | phần tử nâng, phép nâng |
| bump form, extension by 0 | dạng bướu, mở rộng bằng $0$ |
| periods (of a form) | các chu kỳ |
| preimage (points of a regular value) | nghịch ảnh |
| zero (of a vector field), nowhere-vanishing | không điểm, không triệt tiêu ở đâu |
| singular cube, chain of cubes, degenerate cube | hình lập phương kỳ dị, xích lập phương, hình lập phương suy biến |
| triangulation, simplicial complex, simplicial homology | phép tam giác phân, phức đơn hình, đồng điều đơn hình |
| five lemma, homological algebra | bổ đề năm, đại số đồng điều |
| Künneth formula | công thức Künneth |
| perfect pairing | ghép cặp hoàn hảo |
| radial map | phép chiếu xuyên tâm |
| geodesically convex | lồi trắc địa |
| Euler class, Thom class, double complex, spectral sequence | lớp Euler, lớp Thom, phức kép, dãy phổ |
| harmonic form, Hodge theorem | dạng điều hòa, định lý Hodge |
| homogeneous space | không gian thuần nhất |
| oriented (surface) | đã định hướng |

G4 Chapter 11 (distributions and the Frobenius theorem) chose these words. The registry gives phân bố trên đa tạp, đa tạp tích phân, đối hợp (phân bố đối hợp, tính đối hợp), phân bố khả tích, định lý Frobenius, phân lá, lá của phân lá, phân lá Reeb, cấu trúc tiếp xúc and định lý Chow.

| English | Vietnamese |
|---|---|
| plane field, line field, field of $k$-planes | trường mặt phẳng, trường đường thẳng, trường các $k$-phẳng |
| contact form, contact frame | dạng tiếp xúc, khung tiếp xúc |
| contact planes | các mặt phẳng của cấu trúc tiếp xúc (mặt phẳng tiếp xúc stays tangent plane) |
| nowhere zero, with no zero (form, field) | không triệt tiêu ở đâu |
| flat chart, slice | bản đồ phẳng, lát |
| gap (of four flows, of a parking loop) | độ hở (as in G4 Chapter 5) |
| obstruction | vật cản |
| total differential equation | phương trình vi phân toàn phần |
| compatibility condition, defect | điều kiện tương thích, độ lệch |
| integral surface, integrating factor | mặt tích phân, thừa số tích phân |
| Kronecker foliation, Kronecker lines | phân lá Kronecker, các đường Kronecker |
| solid torus, solid cylinder, boundary torus | xuyến đặc, hình trụ đặc, mặt xuyến biên |
| holonomy | holonomy (as in G3) |
| configuration space, heading, wheelbase | không gian cấu hình, hướng, khoảng cách trục |
| iterated brackets, bracket-generating | các móc lặp, sinh bởi móc |
| controllability, control theory, contact geometry | tính điều khiển được, lý thuyết điều khiển, hình học tiếp xúc |
| bilinear covariant (Frobenius), complete system (Clebsch) | hiệp biến song tuyến tính, hệ đầy đủ |
| ideal of forms, closed under $d$ | iđêan các dạng, đóng đối với $d$ |

G4 Chapter 12 (a first look at Lie groups) chose these words. The registry gives nhóm Lie, nhóm các quaternion đơn vị, nhóm Lie ma trận, trường vectơ bất biến trái, đại số Lie, đại số Lie của một nhóm Lie, nhóm con một tham số, ánh xạ mũ của một nhóm Lie, công thức Rodrigues, đồng cấu nhóm Lie, định lý nhóm con đóng, công thức tích Lie, tác động trơn, không gian thuần nhất trơn, phần tử sinh vô cùng bé and phủ kép của SO(3).

| English | Vietnamese |
| --- | --- |
| A first look at (chapter title) | Bước đầu về |
| unitary group, special unitary group, special linear group | nhóm unita, nhóm unita đặc biệt, nhóm tuyến tính đặc biệt |
| affine group, classical groups, topological group | nhóm afin, các nhóm cổ điển, nhóm tôpô |
| left / right translation, left / right invariant | phép tịnh tiến trái / phải, bất biến trái / phải |
| commutator $AB - BA$, structure constants, Jacobi identity | hoán tử, hằng số cấu trúc, đồng nhất thức Jacobi (as G4 Chapter 5) |
| adjoint representation, conjugation | biểu diễn phụ hợp, phép liên hợp |
| Lie subalgebra, Lie algebra homomorphism, simple, semisimple | đại số Lie con, đồng cấu đại số Lie, đơn, nửa đơn |
| boost (Lorentz) | phép tăng tốc (as G2) |
| upper sheet (of the hyperboloid) | tầng trên (as G2) |
| pure quaternion, Hamilton product | quaternion thuần ảo, tích Hamilton |
| identity component, identity element | thành phần đơn vị, phần tử đơn vị |
| loop, constant loop, lift | vòng lặp, vòng lặp hằng, nâng (as G4 Chapter 1) |
| turn (about a unit vector), rotation | phép xoay, phép quay |
| orbit map, Hopf map, Hopf circles, submersion | ánh xạ quỹ đạo, ánh xạ Hopf, đường tròn Hopf, phép ngập |
| parallelizable, immersed subgroup | khả song, nhóm con dìm |
| closed form (of a formula) | công thức tường minh (not dạng đóng) |
| row-sum norm, spanned by | chuẩn tổng hàng, sinh bởi |
| belt trick | mẹo thắt lưng |
| symmetric spaces, root systems, Klein geometry | không gian đối xứng, hệ nghiệm, hình học Klein |

The G4 back matter (milestone check, its answers and Where to go next) chose these words.

| English | Vietnamese |
| --- | --- |
| Milestone check, Answers to the milestone check | Bài kiểm tra cột mốc, Đáp án bài kiểm tra cột mốc |
| Question N | Câu N |
| Integrability and symmetry (heading) | Tính khả tích và đối xứng |
| saddle surface, solid torus, convex cone | mặt yên ngựa, xuyến đặc, nón lồi |
| antipodal map, closed unit ball, skew matrices | ánh xạ xuyên tâm đối, quả cầu đơn vị đóng, ma trận phản đối xứng (as G4 Chapters 1 to 12) |
| homotopy invariant, lift, product rule | bất biến đồng luân, phép nâng, quy tắc tích |
| handle (Morse theory), cobordism, h-cobordism theorem | quai, cobordism, định lý h-cobordism |
| maximal torus, roots (of a compact Lie group) | xuyến tối đại, nghiệm |
| Hamiltonian flow, local invariant, contact manifold | dòng Hamilton, bất biến địa phương, đa tạp tiếp xúc |
| space-time, Lorentz metric, rigid body, conserved quantity | không thời gian, mêtric Lorentz, vật rắn, đại lượng bảo toàn |
| currents (geometric measure theory) | các dòng (current) |

### 5.5 Probability theory (P3)

The P3 front matter chose these words. The chapters of P3 may make some of them registry concepts, and then the registry term rules.

| English | Vietnamese |
|---|---|
| law (of a random variable) | phân phối |
| filtration | bộ lọc |
| tail event | biến cố đuôi |
| zero-one law | luật 0-1 |
| tightness | tính chặt |
| uniform integrability | tính khả tích đều |
| portmanteau theorem | định lý portmanteau |
| cumulant generating function | hàm sinh tích lũy |
| rate function | hàm tốc độ |
| exponential tilting | phép nghiêng mũ |
| regular conditional law | phân phối có điều kiện chính quy |
| optional stopping (theorem) | (định lý) dừng tùy chọn |
| Markov kernel | hạch Markov |
| Q-matrix | ma trận Q |
| π-system, λ-system, Dynkin system | π-hệ (registry), λ-hệ, hệ Dynkin (registry) |
| a.s. (in $\xrightarrow{\text{a.s.}}$) | h.c.c., as in P1 |

P3 Chapter 1 chose these words. They are not registry concepts.

| English | Vietnamese |
|---|---|
| null event | biến cố không đáng kể |
| null set | tập có độ đo không |
| equal in law | bằng nhau theo phân phối |
| canonical model | mô hình chính tắc |
| good-sets principle | nguyên lý tập tốt |
| generator (of a σ-algebra) | họ sinh |
| product model, binary-digit model | mô hình tích, mô hình chữ số nhị phân |
| dyadic rational, dyadic interval | số hữu tỉ nhị phân, khoảng nhị phân |
| seed, generator (random numbers) | hạt giống, bộ sinh |
| quantile transform | phép biến đổi phân vị |
| standard Borel space | không gian Borel chuẩn |
| cell (of a partition) | ô |
| decide (an event) | quyết định |
| live on (a set) | tập trung trên |
| ternary expansion | khai triển tam phân |
| Lebesgue decomposition | phân tích Lebesgue |
| strongly measurable | đo được mạnh |
| finite-dimensional distributions | phân phối hữu hạn chiều |

P3 Chapter 2 chose these words. They are not registry concepts.

| English | Vietnamese |
|---|---|
| standard machine (simple, nonnegative, integrable) | quy trình chuẩn |
| spikes, typewriter, flip | các gai, dãy máy chữ, phép lật |
| escaped mass | khối lượng thoát đi |
| tail mean, empirical tail mean | kỳ vọng đuôi, kỳ vọng đuôi thực nghiệm |
| heavy tail | đuôi nặng |
| uniformly absolutely continuous | liên tục tuyệt đối đều |
| convergence in mean square | hội tụ theo trung bình bình phương |
| moment of order p | mômen bậc p |
| mutually singular | kỳ dị lẫn nhau |
| tilted probability | xác suất đã nghiêng |
| telescoping product | tích thu gọn |
| biased coin | đồng xu lệch |
| conjugate exponent | số mũ liên hợp |
| line of support | đường thẳng tựa |
| law of the unconscious statistician | luật của nhà thống kê vô thức, as in P1 |

P3 Chapter 3 chose these words. They are not registry concepts.

| English | Vietnamese |
|---|---|
| pairwise independent, mutually independent | độc lập từng đôi, độc lập toàn phần |
| outcome, equally likely | kết cục, đồng khả năng |
| fair coin, fair bit, fair signs | đồng xu cân đối, bit cân đối, các dấu cân đối |
| head, tail (of a coin) | mặt ngửa, mặt sấp |
| longest run (of heads) | chuỗi (mặt ngửa) liên tiếp dài nhất |
| derandomization | khử ngẫu nhiên |
| cut (of a graph), large cut | lát cắt, lát cắt lớn; the maximum cut problem is bài toán lát cắt cực đại (registry `max-cut`) |
| tail variable | biến đuôi |
| exchangeable event, symmetric set | biến cố hoán đổi được (a form of the registry term σ-đại số hoán đổi được), tập đối xứng; an exchangeable sequence is a dãy hoán đổi được (registry `exchangeable`) |
| recurrence (of a random walk) | tính hồi quy |
| centred terms, three series theorem | các số hạng đã quy tâm, định lý ba chuỗi |
| bond percolation, square lattice, open cluster | thấm cạnh, lưới vuông, cụm mở |
| crossing (a box) | băng qua |
| normal number, normal in base 2 | số chuẩn tắc, chuẩn tắc trong cơ số $2$ |
| Pólya urn | bình Pólya |
| backward martingale | martingale ngược |
| union bound | cận hợp, as in P1 |

P3 Chapter 4 chose these words. The registry gives chuỗi ngẫu nhiên, bất đẳng thức cực đại Kolmogorov, định lý ba chuỗi, bổ đề Kronecker, luật mạnh Kolmogorov and luật lôgarit lặp. The whole volume writes i.i.d. in prose as độc lập cùng phân phối, as the registry term mẫu độc lập cùng phân phối does.

| English | Vietnamese |
|---|---|
| path (of partial sums), band | đường đi, dải |
| series with (random) signs | chuỗi có dấu ngẫu nhiên |
| summable variances | tổng các phương sai hữu hạn |
| truncation, level (of truncation) | phép cắt cụt, mức |
| symmetrization, independent copy | phép đối xứng hóa, bản sao độc lập |
| sufficiency, necessity | điều kiện đủ, điều kiện cần |
| lower maximal inequality, Lévy's inequality | bất đẳng thức cực đại dưới, bất đẳng thức Lévy |
| sum by parts | phép lấy tổng từng phần |
| running mean, weighted average | trung bình chạy, trung bình có trọng số |
| the converse (of the strong law) | định lý đảo |
| renewal counts, renewal theory | số lần đổi mới, lý thuyết đổi mới |
| lifetime, spare parts | tuổi thọ, phụ tùng thay thế |
| sup distance | khoảng cách sup |
| entropy of a source | entropy của một nguồn |
| spread, standard deviation | độ phân tán, độ lệch chuẩn |

P3 Chapter 5 chose these words. The registry gives tập liên tục, định lý portmanteau, định lý ánh xạ liên tục, định lý chọn Helly, chặt (tính chặt, họ chặt), định lý Prokhorov, định lý biểu diễn Skorokhod, bổ đề Slutsky and mêtric Lévy-Prokhorov (forms khoảng cách Lévy, khoảng cách Lévy-Prokhorov).

| English | Vietnamese |
|---|---|
| weak convergence, convergence in distribution | hội tụ yếu, hội tụ theo phân phối |
| histogram | biểu đồ tần suất |
| strict (inequality) | ngặt (not chặt, which means tight here) |
| defective distribution function, defective limit | hàm phân phối khuyết, giới hạn khuyết |
| right continuous, left continuous | liên tục bên phải, liên tục bên trái |
| open ball, closed ball | hình cầu mở, hình cầu đóng |
| point mass, atom, jump | khối lượng điểm, nguyên tử, bước nhảy |
| closed set form, open set form (of the portmanteau theorem) | dạng tập đóng, dạng tập mở |
| Kolmogorov distance, uniform distance | khoảng cách Kolmogorov, khoảng cách đều |
| quantile coupling, mean gap | phép ghép cặp phân vị, khoảng cách trung bình |
| lattice law | phân phối lưới |
| equicontinuity, totally bounded | tính đồng liên tục, hoàn toàn bị chặn |
| second countable, Urysohn's metrization theorem | đếm được thứ hai, định lý mêtric hóa Urysohn |
| path (of a process), Donsker's theorem | quỹ đạo, định lý Donsker |
| t statistic, level (of a test) | thống kê t, mức ý nghĩa |
| bisection | phương pháp chia đôi |

P3 Chapter 6 chose these words. The registry gives biến ngẫu nhiên phức, hàm đặc trưng, công thức nghịch đảo, định lý liên tục Lévy, phương pháp Cramér-Wold and định lý Bochner.

| English | Vietnamese |
|---|---|
| bounded convergence theorem (@cor:mct-bounded) | định lý hội tụ bị chặn, as in N6; the dominated one is định lý hội tụ bị trội (section 4) |
| empirical characteristic function | hàm đặc trưng thực nghiệm |
| tail bound, Taylor bound | cận đuôi, cận Taylor |
| rate $\lambda$ (exponential law) | cường độ $\lambda$, as in P3 Chapter 2 |
| standard Cauchy | Cauchy chuẩn tắc |
| fair sign, point mass | dấu cân đối, khối lượng điểm |
| Pólya's criterion, Pólya's theorem | tiêu chuẩn Pólya, định lý Pólya |
| midpoint rule, trapezoid rule, Simpson's rule | công thức trung điểm, công thức hình thang, công thức Simpson (as the registry) |
| sine integral | tích phân sin |
| lognormal law and its twin | phân phối lôga chuẩn và phân phối song sinh của nó |
| analytic continuation, radius of convergence | thác triển giải tích, bán kính hội tụ |
| stable law, infinitely divisible law | phân phối ổn định, phân phối khả phân vô hạn |
| smoothing inequality, Berry-Esseen bound | bất đẳng thức làm trơn, cận Berry-Esseen |
| mixture | hỗn hợp |

P3 Chapter 7 chose these words. The registry gives mảng tam giác, điều kiện Lindeberg, điều kiện Lyapunov, định lý Lindeberg-Feller, vectơ Gauss, định lý Berry-Esseen, miền hấp dẫn, phân phối ổn định and phân phối khả phân vô hạn. The last two were "luật ổn định" and "luật khả phân vô hạn" in concepts/P.yaml; they follow the row "law (of a random variable) = phân phối" above.

| English | Vietnamese |
|---|---|
| share (of the variance) | tỉ phần (của phương sai) |
| heavy term, heavy array | số hạng nặng, mảng nặng |
| fair signs, weighted signs | dấu cân đối, dấu có trọng số |
| spread ($s_n$) | độ phân tán |
| replacement method | phương pháp thay thế |
| smoothing kernel | nhân làm trơn |
| Lyapunov's ratio | tỉ số Lyapunov |
| Pearson's chi-squared statistic | thống kê khi bình phương Pearson |
| bivariate normal law | phân phối chuẩn hai chiều |
| positive semidefinite | nửa xác định dương |
| slowly varying factor | thừa số biến thiên chậm |
| one-sided Lévy law | phân phối Lévy một phía |
| martingale differences | hiệu martingale |
| Stirling numbers of the first kind | số Stirling loại một |

P3 Chapter 8 (large deviations and Cramér's theorem) chose these words. The registry gives hàm sinh tích lũy, biến đổi Legendre, hàm tốc độ, phép nghiêng mũ, định lý Cramér, nguyên lý độ lệch lớn, entropy tương đối, phương pháp kiểu and định lý Sanov.

| English | Vietnamese |
|---|---|
| large deviations, rare event | độ lệch lớn, biến cố hiếm |
| tilted law, tilt | phân phối nghiêng, phép nghiêng |
| Chernoff bound, Hoeffding's inequality | cận Chernoff, bất đẳng thức Hoeffding |
| sharp (bound), sharp in the exponent | chặt, chặt về số mũ |
| convex conjugate, good rate function | liên hợp lồi, hàm tốc độ tốt |
| essential infimum and supremum | cận dưới cốt yếu và cận trên cốt yếu |
| endpoint, edge (of an interval) | đầu mút |
| type, type class, alphabet | kiểu, lớp kiểu, bảng chữ cái |
| empirical law, probability simplex | phân phối thực nghiệm, đơn hình xác suất |
| conjugate distribution (Cramér) | phân phối liên hợp |
| ruin probability, Cramér-Lundberg model, Lundberg's bound | xác suất phá sản, mô hình Cramér-Lundberg, cận Lundberg |
| claim, premium, capital | khoản bồi thường, phí bảo hiểm, vốn |
| Chernoff information, error (of a test) | thông tin Chernoff, sai lầm |
| composite hypotheses | giả thuyết hợp |
| geometric random variable | biến ngẫu nhiên hình học |
| plain estimate, relative error | ước lượng thông thường, sai số tương đối |

P3 Chapter 9 (conditional expectation) chose these words. The registry gives xác suất có điều kiện theo σ-đại số, độc lập có điều kiện, hạch xác suất, phân phối có điều kiện chính quy and phép phân rã độ đo.

| English | Vietnamese |
|---|---|
| conditional expectation given $\mathcal{G}$, given $Y = y$ | kỳ vọng có điều kiện theo $\mathcal{G}$, khi biết $Y = y$ (as in P1 Chapter 8) |
| $\mathcal{G}$-measurable | $\mathcal{G}$-đo được |
| version | phiên bản |
| tower rule | quy tắc tháp |
| taking out what is known | lấy ra phần đã biết |
| best guess in mean square | dự đoán tốt nhất theo bình phương trung bình |
| root mean square error | căn sai số bình phương trung bình |
| level of information | mức thông tin |
| coarser partition, cell | phân hoạch thô hơn, ô |
| dyadic interval | khoảng nhị phân |
| paradox of Borel and Kolmogorov, great circle | nghịch lý Borel-Kolmogorov, đường tròn lớn |
| coin with a random bias | đồng xu có độ lệch ngẫu nhiên |
| prior, posterior | tiên nghiệm, hậu nghiệm |
| rule of succession | quy tắc kế tiếp |
| exchangeable | hoán đổi được |
| Schur complement | phần bù Schur |
| Kalman filter, Kalman gain, innovation | bộ lọc Kalman, hệ số Kalman, phần đổi mới |
| prediction step, update step | bước dự đoán, bước cập nhật |
| measurement noise, state noise | nhiễu đo, nhiễu trạng thái |
| binned sample, bin | mẫu chia ô, ô |
| affine | afin (as in P3 Chapter 8) |
| strongly measurable | đo được mạnh |
| in the wide sense (Doob) | theo nghĩa rộng |

P3 Chapter 10 (martingales) chose these words. The registry gives bộ lọc, thích nghi, martingale, martingale dưới, martingale trên, khả đoán, phép biến đổi martingale, thời điểm dừng, σ-đại số của quá khứ, quá trình dừng, định lý dừng tùy chọn, phân tích Doob, bất đẳng thức cực đại Doob, bất đẳng thức $L^p$ của Doob and bất đẳng thức Azuma-Hoeffding.

| English | Vietnamese |
|---|---|
| fair game | trò chơi công bằng |
| fair walk, stopped walk | bước ngẫu nhiên công bằng, bước ngẫu nhiên dừng |
| doubling strategy, betting strategy, betting system | chiến lược gấp đôi, chiến lược đặt cược, hệ thống đặt cược |
| stake, round, gain | tiền cược, ván, lãi |
| gambler, a casino of gamblers | con bạc, một sòng bạc đầy con bạc |
| gambler's ruin, ruin probability | bài toán phá sản của con bạc, xác suất phá sản |
| increment, bounded increments, bounded differences | số gia, số gia bị chặn, hiệu bị chặn |
| compensator | quá trình bù |
| natural filtration | bộ lọc tự nhiên |
| hitting time, exit time | thời điểm chạm, thời điểm thoát |
| Wald's identities | các đẳng thức Wald |
| Pólya's urn | bình Pólya |
| overlap (of a word) | độ chồng |
| waiting time of a word | thời gian chờ một từ |
| empty bins, bin | các hộp rỗng, hộp |
| chromatic number, independence number | sắc số, số độc lập |
| longest common subsequence | dãy con chung dài nhất |
| McDiarmid's inequality, Hoeffding's lemma | bất đẳng thức McDiarmid, bổ đề Hoeffding |
| running maximum | cực đại tích lũy |
| predictable quadratic variation | biến phân bậc hai khả đoán |
| drift, overshoot | độ trôi, phần vượt quá |
| discrete stochastic integral | tích phân ngẫu nhiên rời rạc |
| house edge, bold play | lợi thế của nhà cái, lối chơi táo bạo |
| Doob's semi-martingale, lower semi-martingale | kept in English inside quotation marks |

P3 Chapter 11 (martingale convergence) chose these words. The registry gives bình Pólya, lần vượt lên, bất đẳng thức lần vượt lên, định lý hội tụ martingale, martingale khả tích đều, martingale đóng, định lý đi lên của Lévy, luật 0-1 của Lévy, martingale ngược, lưỡng phân Kakutani, hoán đổi được and σ-đại số hoán đổi được (exchangeable events are biến cố hoán đổi được).

| English | Vietnamese |
|---|---|
| run (of the urn, of a simulation), draw | lần chạy, lần rút |
| path (of a process) | quỹ đạo |
| beta law, beta density, beta-binomial law | phân phối beta, mật độ beta, phân phối beta-nhị thức (lowercase, as the English writes it here) |
| Kolmogorov distance | khoảng cách Kolmogorov |
| buy-low strategy, share, trader, trade | chiến lược mua thấp, cổ phiếu, nhà giao dịch, lượt giao dịch |
| holding (at time $k$), holding times | lượng nắm giữ, các thời gian lưu |
| completed upcrossing, downcrossing | lần vượt lên trọn vẹn, lần vượt xuống |
| gain, bound (figure labels) | lợi nhuận, cận |
| overshoot | nhảy qua |
| branching process, normed branching process, generation, offspring mean | quá trình phân nhánh, quá trình phân nhánh chuẩn hóa, thế hệ, số con trung bình |
| extinction, die out | sự tuyệt chủng, bị tuyệt chủng |
| reflection principle | nguyên lý phản xạ |
| $X$ closes $(X_n)$, closing variable | $X$ đóng $(X_n)$, biến đóng |
| forward martingale | martingale xuôi |
| dyadic interval, dyadic average | khoảng nhị phân, trung bình nhị phân |
| still undecided | còn chưa ngã ngũ |
| logarithmic time axis | trục thời gian theo thang lôgarit |
| tail variable, trivial ($\sigma$-algebra) | biến đuôi, tầm thường |
| Lebesgue's differentiation theorem | định lý vi phân Lebesgue |
| block (of a partition), refines | khối, mịn hơn |
| singular (laws), equivalent (laws) | kỳ dị, tương đương |
| completing the square | đưa về bình phương đủ |
| irreducible recurrent chain, stationary sequence | xích tối giản hồi quy, dãy dừng |
| contagion | sự lây nhiễm |

P3 Chapter 12 (Markov processes) chose these words. The registry gives hạch Markov, xích chính tắc, định lý Ionescu-Tulcea, tính Markov mạnh, quá trình Poisson, phép tỉa, ma trận Q, xích nhảy, thời gian lưu, xích Markov thời gian liên tục, xích sinh tử and hàng đợi M/M/1.

| English | Vietnamese |
|---|---|
| rate of a Poisson process or exponential law; arrival rate | cường độ; cường độ đến (as P1 Chapter 6) |
| rates $q(x, y)$ of a chain, rate out of $x$, birth, death and service rates | các tốc độ $q(x, y)$, tốc độ rời khỏi $x$, tốc độ sinh, tốc độ chết, tốc độ phục vụ |
| kernel, probability kernel | hạch, hạch xác suất (the P3 front matter and Chapter 1 plan now say hạch Markov, not nhân Markov) |
| state space, initial law, stationary law | không gian trạng thái, phân phối ban đầu, phân phối dừng (as P1 Chapter 12) |
| visit, first visit; return; excursion | thăm, lần thăm đầu tiên (as P1); lần quay lại; chuyến đi |
| hitting time, first step analysis, harmonic | thời điểm chạm, phân tích bước đầu, điều hòa |
| first return time (P4 Chapter 2, concept return-time) | thời điểm quay lại đầu tiên; the mean return time is thời gian quay lại trung bình, as P1 and P3 write it. Not thời điểm trở về. The return time of a flow (5.1) stays thời gian quay về |
| shift (operator), shifted process, coordinate process, path space | phép dịch, quá trình dịch, quá trình tọa độ, không gian quỹ đạo |
| Chapman-Kolmogorov equation; backward / forward equation | phương trình Chapman-Kolmogorov; phương trình ngược / phương trình xuôi Kolmogorov |
| matrix exponential, semigroup, explosion, jump times, jump matrix | hàm mũ ma trận, nửa nhóm, sự bùng nổ, các thời điểm nhảy, ma trận nhảy |
| stochastic matrix | ma trận ngẫu nhiên (as P1) |
| arrival, arrival time, interarrival gap, counting process | lần đến, thời điểm đến, khoảng cách (giữa hai lần đến), quá trình đếm |
| superposition, merging, marked, colouring theorem | phép chồng chất, phép gộp, được đánh dấu, định lý tô màu |
| inspection paradox, covering gap, age, residual time, length bias | nghịch lý kiểm tra, khoảng cách phủ, tuổi, thời gian còn lại, thiên lệch theo độ dài |
| order statistics, simplex, finite-dimensional laws | thống kê thứ tự, đơn hình, các phân phối hữu hạn chiều |
| queue, customer, server, service time, in service, turned away | hàng đợi, khách hàng, người phục vụ, thời gian phục vụ, đang được phục vụ, bị từ chối |
| the number in the system, the line (waiting customers) | số khách trong hệ thống, hàng chờ |
| load or traffic intensity $\lambda/\mu$, Little's law, stationary regime | cường độ tải, định luật Little, chế độ dừng |
| event-driven (simulation) | điều khiển bởi sự kiện |
| drift; time average; second moment | độ trôi; trung bình theo thời gian; mômen bậc hai |
| scaling and squaring | phương pháp chia tỉ lệ và bình phương |
| molecule, form (of the molecule) | phân tử, dạng |

P3 Chapter 13 (Brownian motion) chose these words. The registry gives quá trình Gauss, chuyển động Brown, các hàm Schauder, độ đo Wiener, phép co giãn Brown and biến phân bậc hai.

| English | Vietnamese |
| --- | --- |
| A first look at (chapter title) | Bước đầu về |
| path, increment, mesh, level | quỹ đạo, số gia, bước lưới, mức |
| heads, tails | mặt ngửa, mặt sấp |
| rescaled walk, lattice point, grid path, grid time | bước ngẫu nhiên co giãn, điểm lưới, quỹ đạo lưới, thời điểm lưới |
| zigzag, rough (path), polygon | đường răng cưa, gồ ghề, đường gấp khúc |
| mean function, positive semidefinite, consistent (laws) | hàm kỳ vọng, nửa xác định dương, tương thích |
| mapping theorem | định lý ánh xạ liên tục (as P3 Chapter 5) |
| tent (Schauder function) | hàm lều (as N7) |
| panel (of a figure), box (in a panel), window | ô, khung, cửa sổ |
| pre-Brownian motion, germ σ-algebra, coordinate σ-algebra | chuyển động tiền Brown, σ-đại số mầm, σ-đại số tọa độ |
| modulus of continuity, Gaussian tail bound, M-test | môđun liên tục, cận đuôi Gauss, tiêu chuẩn M |
| midpoint construction, bridge law, null set, image law | cách dựng bằng trung điểm, phân phối cầu, tập có độ đo không, phân phối ảnh |
| weak Markov property, zeros (of a path) | tính Markov yếu, không điểm |
| bias (of a simulation), standard error, Siegmund's correction | độ chệch, sai số chuẩn, hiệu chỉnh Siegmund |
| overshoot, mirror image, histogram, bin | phần vượt quá (as P3 Chapter 10), ảnh gương, biểu đồ tần suất, ô |
| Lévy processes, diffusions, stochastic calculus, Itô's formula | các quá trình Lévy, các quá trình khuếch tán, giải tích ngẫu nhiên, công thức Itô |
| pollen grains, molecular impacts, displacement | hạt phấn hoa, va chạm phân tử, độ dời |

P3 back matter (where to go next, symbol tables) chose these words.

| English | Vietnamese |
| --- | --- |
| Section (column of a symbol table) | Mục |
| Further on (heading) | Xa hơn nữa |
| Gibbs measure, phase transition | độ đo Gibbs, chuyển pha |
| exposure martingale, bounded differences inequality | martingale phơi bày, bất đẳng thức hiệu bị chặn |
| multiple recurrence theorem, spectral gap, coupling | định lý hồi quy bội, khe phổ, phép ghép cặp |
| Donsker's invariance principle | nguyên lý bất biến Donsker |
| one-semester path leaves out a section | lộ trình này bỏ qua một mục |

The P4 front and back matter chose these words. The registry gives phân phối dừng, trạng thái tạm thời, trạng thái hồi quy dương, ghép cặp, khoảng cách biến phân toàn phần, chặt, quá trình phân nhánh, xác suất tuyệt chủng, ma trận Q, luật lôgarit lặp, quá trình Gauss and chuyển động Brown. The P4 chapters follow these rows unless the registry later gives another word.

| English | Vietnamese |
| --- | --- |
| Stochastic Processes (title of P4) | Quá trình ngẫu nhiên |
| index set, product σ-algebra, Polish space | tập chỉ số, σ-đại số tích, không gian Ba Lan |
| transient, null recurrent, positive recurrent | tạm thời, hồi quy không, hồi quy dương (as P1) |
| excursion, test function, superharmonic | chuyến đi (as P3), hàm thử, siêu điều hòa |
| Foster's criterion, Foster-Lyapunov criteria | tiêu chuẩn Foster, các tiêu chuẩn Foster-Lyapunov |
| mixing time, strong stationary time, separation distance | thời gian trộn, thời điểm đạt phân phối dừng mạnh (not thời điểm dừng mạnh, since thời điểm dừng is a stopping time; was thời điểm cân bằng mạnh until P4 Chapter 4), khoảng cách tách |
| spectral gap, absolute spectral gap, relaxation time | khe phổ, khe phổ tuyệt đối, thời gian hồi phục |
| conductance, flow from $A$ to $B$ | độ dẫn, luồng từ $A$ đến $B$ |
| riffle shuffle, cutoff (phenomenon) | xáo bài kiểu riffle (as P1; the registry said tráo until P4 Chapter 4), hiện tượng ngưỡng |
| Poisson point process, intensity measure, mapping, thinning, marking | quá trình điểm Poisson, độ đo cường độ, phép ánh xạ, phép tỉa, phép đánh dấu |
| Campbell's theorem, Poisson clocks | định lý Campbell, các đồng hồ Poisson |
| explosion, explosion time; network (of queues) | sự bùng nổ, thời điểm bùng nổ; mạng hàng đợi |
| renewal function, renewal reward, renewal equation, residual life | hàm đổi mới, phần thưởng đổi mới, phương trình đổi mới, thời gian còn lại (as P3) |
| arithmetic law (renewal theory) | phân phối có dạng lưới |
| total progeny, offspring law, criticality, several types | tổng số con cháu, phân phối của số con, tính tới hạn, nhiều loại |
| epidemic, basic reproduction number, family line, male line | dịch bệnh, số sinh sản cơ bản, dòng họ, dòng nam |
| covariance function, spectral measure, Gaussian process regression | hàm hiệp phương sai, độ đo phổ, hồi quy quá trình Gauss |
| Wiener's series, Kolmogorov-Chentsov theorem, Blumenthal's law | chuỗi Wiener, định lý Kolmogorov-Chentsov, luật Blumenthal |
| Lévy's modulus (of continuity), zero set, last zero | môđun liên tục Lévy, tập không điểm, không điểm cuối cùng |
| (first) passage time at $a$ | thời điểm chạm mức $a$ (lần đầu) |
| Dynkin's formula, Skorokhod embedding, sup norm | công thức Dynkin, phép nhúng Skorokhod, chuẩn sup |
| milestone, link section | cột mốc, mục liên kết |
| record (of a data set), licence, trace (of rain) | bản ghi, giấy phép, mưa vết |
| chi-square statistic, sample variance | thống kê khi bình phương, phương sai mẫu |
| spin system, giant component, Dirichlet process | hệ spin, thành phần khổng lồ, quá trình Dirichlet |
| P10, P13, P17, C13, C23, C24 (titles) | P10 Thấm và các mô hình lưới, P13 Hệ hạt tương tác và tính phổ quát KPZ, P17 Thống kê Bayes phi tham số, C13 Phương pháp Monte Carlo, C23 Toán sinh học, C24 Lý thuyết điều khiển |

P4 Chapter 1 (the Kolmogorov extension theorem) chose these words. Separable stays khả li, as in section 2.1, and well defined is xác định tốt.

| English | Vietnamese |
| --- | --- |
| projective family, premeasure, outer measure | họ xạ ảnh, tiền độ đo, độ đo ngoài |
| Ulam's lemma, Hewitt-Savage law | bổ đề Ulam, luật Hewitt-Savage |
| lower triangular, Cholesky factor | tam giác dưới, nhân tử Cholesky |
| (continuous) modification, separable version | bản sửa đổi (liên tục), phiên bản khả li |
| jointly measurable, marginal (law) | đo được đồng thời, phân phối biên |
| continuity from below, restriction (map) | tính liên tục từ dưới, phép thu hẹp |
| limit path, base (of a cylinder), window, box | quỹ đạo giới hạn, đáy, cửa sổ, hộp |
| trace (of the Borel sets) | vết |
| red ball, black ball; draw; run (of a simulation) | bi đỏ, bi đen; lần rút; lần chạy |
| Go test | phép thử Go |

P4 Chapter 2 (Markov chains on a countable set) chose these words. The registry gives thời điểm chạm, thời điểm quay lại đầu tiên, chuyến đi của xích, độ đo bất biến của xích, trạng thái hồi quy không, công thức Kac and định lý ergodic cho xích Markov. Aperiodic is không tuần hoàn, and a class of a periodic chain is a lớp tuần hoàn.

| English | Vietnamese |
| --- | --- |
| irreducible, transient, recurrent | tối giản, tạm thời, hồi quy |
| positive recurrent, null recurrent | hồi quy dương, hồi quy không |
| aperiodic, period, cyclic class | không tuần hoàn, chu kỳ, lớp tuần hoàn |
| closed class, communicating class | lớp đóng, lớp liên thông |
| reflected walk, birth-death chain, Ehrenfest chain | bước ngẫu nhiên phản xạ, xích sinh tử, xích Ehrenfest |
| coupling, total variation distance, detailed balance | ghép cặp, khoảng cách biến phân toàn phần, cân bằng chi tiết |
| strong Markov property, Birkhoff average | tính Markov mạnh, trung bình Birkhoff |
| wet day, dry day, weather station | ngày mưa, ngày khô, trạm |

P4 Chapter 3 (harmonic functions, martingales and Foster-Lyapunov criteria) chose these words. The registry gives hàm điều hòa của xích, nghiệm không âm nhỏ nhất, hàm siêu điều hòa của xích, tính chất Liouville của xích, độ trôi của hàm and tiêu chuẩn Foster-Lyapunov. The queue words follow the P3 table: hàng chờ, cường độ tải. A hitting time stays thời điểm chạm, but a mean hitting time is thời gian chạm trung bình, since a mean is a length of time.

| English | Vietnamese |
| --- | --- |
| hitting probability, mean hitting time | xác suất chạm, thời gian chạm trung bình |
| drift condition, geometric drift, geometric rate | điều kiện độ trôi, độ trôi hình học, tốc độ hình học |
| Foster's criterion, comparison theorem, stationary mean | tiêu chuẩn Foster, định lý so sánh, trung bình dừng |
| exponential tail, harmonic power, critical value | đuôi mũ, lũy thừa điều hòa, giá trị tới hạn |
| Doob's convergence theorem, deterministic chain | định lý hội tụ Doob, xích tất định |
| homogeneous of degree, unit sphere, concave | thuần nhất bậc, mặt cầu đơn vị, lõm |
| test function, Lyapunov function | hàm thử, hàm Lyapunov |

P4 Chapter 4 (mixing, a first look) chose these words. The registry gives thời gian trộn, xích lười, thời điểm đạt phân phối dừng mạnh, khoảng cách tách, xáo bài kiểu riffle, khe phổ, thời gian hồi phục, độ dẫn của xích and bất đẳng thức Cheeger cho xích. Two registry terms change in this chapter, as the P4 lead agreed: a strong stationary time was thời điểm dừng mạnh, which reads as a strong stopping time, and a riffle shuffle was tráo bài kiểu riffle, while P1 to P4 say xáo. At the bold term, a half sentence in the Vietnamese only says that mạnh belongs to the time.

| English | Vietnamese |
|---|---|
| rising sequence; break (in a deck) | dãy đi lên; chỗ ngắt |
| top-to-random shuffle; inverse shuffle; packet | phép xáo từ trên xuống ngẫu nhiên; phép xáo ngược; xấp bài |
| birthday problem; coupon collector | bài toán ngày sinh; người sưu tầm phiếu |
| lazy version; lazy walk; bottleneck | phiên bản lười; bước đi lười; chỗ thắt cổ chai |
| stationary flow; detailed balance | luồng dừng; cân bằng chi tiết |
| target; proposal; mode (Metropolis); sampler | phân phối mục tiêu; phân phối đề xuất; mốt; bộ lấy mẫu |
| submultiplicative; level set; sweep | dưới nhân tính; tập mức; phép quét |
| normalized Laplacian; spectral clustering | ma trận Laplace chuẩn hóa; phân cụm phổ |

P4 Chapter 5 (Poisson point processes) chose these words. The registry gives độ đo đếm, hàm log hợp lý and kiểm định độ phù hợp, and the mapping theorem is always định lý ánh xạ cho quá trình Poisson. A rate function of a Poisson process is hàm cường độ, since the registry rate of a Poisson process is cường độ; the hàm tốc độ of large deviations is another concept.

| English | Vietnamese |
|---|---|
| Laplace functional; random counting measure; unit point mass | phiếm hàm Laplace; độ đo đếm ngẫu nhiên; khối lượng điểm đơn vị |
| rate function (of a Poisson process); time change | hàm cường độ; phép đổi thời gian |
| two-level rate; change time | cường độ hai mức; thời điểm thay đổi |
| shot noise; electrode; current | nhiễu bắn; điện cực; dòng điện |
| jump law; Lévy measure; Lévy-Khintchine formula | phân phối bước nhảy; độ đo Lévy; công thức Lévy-Khintchine |
| gamma process; Brownian part; stationary increments | quá trình gamma; phần Brown; số gia dừng |
| adjustment coefficient | hệ số điều chỉnh |
| aftershocks; horse kicks; corps-year | dư chấn; bị ngựa đá; quân đoàn-năm |
| monotone class argument | lập luận lớp đơn điệu |

P4 Chapter 6 (continuous-time Markov chains and queues) chose these words. The registry gives thời điểm bùng nổ, xích tối tiểu, quá trình Yule, phương trình lùi Kolmogorov, phương trình tiến Kolmogorov, xích đều hóa, hàng đợi M/M/c, đảo thời gian của xích, định lý Burke and mạng Jackson. A server is người phục vụ, as in P3 and the P4 front matter. The jump rates $q(x, y)$ and the birth, death and service rates of a chain are tốc độ; a Poisson, arrival or outside rate stays cường độ, as for the rate of a Poisson process.

| English | Vietnamese |
|---|---|
| offered load; load | tải đưa đến; cường độ tải |
| agent; help desk; call centre; caller | nhân viên; tổng đài hỗ trợ; trung tâm cuộc gọi; người gọi |
| station; open network; product form | trạm; mạng mở; dạng tích |
| traffic equations; routing matrix | các phương trình lưu lượng; ma trận định tuyến |
| total rate; outside rate | cường độ tổng; cường độ từ bên ngoài |
| Erlang's formula; Kendall's notation | công thức Erlang; ký hiệu Kendall |
| embedded Markov chain; pure birth chain; uniformization | xích Markov nhúng; xích sinh thuần túy; phép đều hóa |
| reversed Q-matrix; equilibrium | ma trận Q đảo thời gian; trạng thái cân bằng |
| arrival; departure; flow into, out of | lần đến; lần rời đi; dòng chảy vào, ra |
| difference quotient; integral test | tỉ sai phân; tiêu chuẩn tích phân |

P4 Chapter 7 (renewal theory) chose these words. The registry gives quá trình đổi mới, hàm đổi mới, định lý đổi mới sơ cấp, phương trình đổi mới, định lý đổi mới Blackwell, khả tích Riemann trực tiếp, định lý đổi mới then chốt, định lý đổi mới có thưởng, quá trình tái sinh, định luật Little, hàng đợi M/G/1 and định lý giới hạn trung tâm cho xích Markov. The six registry entries of this chapter that said "định lí" now say "định lý", as everywhere else. Residual life is thời gian còn lại, as in the P4 front matter. A weather record is chuỗi số liệu. As in Chapters 5 and 6, an arrival rate is cường độ.

| English | Vietnamese |
|---|---|
| residual life; age; inspection paradox | thời gian còn lại; tuổi; nghịch lý kiểm tra |
| arithmetic (lattice) law; span | phân phối có dạng lưới; bước |
| locally bounded; upper sum; lower sum | bị chặn địa phương; tổng trên; tổng dưới |
| size-biased law; reward; cycle | phân phối thiên lệch theo kích thước; phần thưởng; chu kỳ |
| regeneration times; block sum; Foster's criterion | các thời điểm tái sinh; tổng khối; tiêu chuẩn Foster |
| Pollaczek-Khinchine formula; load; drift | công thức Pollaczek-Khinchine; cường độ tải; độ trôi |
| standardized count; geometric tails; fluctuations | số đếm chuẩn hóa; đuôi hình học; dao động |

P4 Chapter 8 (branching processes) chose these words. The registry gives quá trình phân nhánh, tổng số con cháu and quá trình phân nhánh nhiều loại, and the P4 front and back matter now use the same words in place of tổng số hậu duệ and nhiều kiểu. The words of an epidemic follow the N4 chapter: dễ nhiễm, đang nhiễm, đã hồi phục.

| English | Vietnamese |
|---|---|
| line (of descent); individual; founder; descendants | dòng họ, dòng; cá thể; cá thể gốc; con cháu |
| spine; tree with a spine; change of law | xương sống; cây có xương sống; phép đổi phân phối |
| Lotka's law; Yaglom's law; Borel law; Dwass's formula | phân phối Lotka; định luật Yaglom; phân phối Borel; công thức Dwass |
| scaled size; mean matrix; singular process | kích thước co giãn; ma trận trung bình; quá trình suy biến |
| susceptible; infective; recovered; immune | dễ nhiễm; đang nhiễm; đã hồi phục; miễn dịch |
| final size; outbreak; case; contact | quy mô cuối cùng; đợt bùng phát; ca; tiếp xúc |

P4 Chapter 9 (Gaussian processes) chose these words. The registry gives hàm hiệp phương sai, quá trình dừng, quá trình dừng yếu, độ đo phổ của quá trình dừng, quá trình Ornstein-Uhlenbeck, cầu Brown, chuyển động Brown phân thứ, khai triển Karhunen-Loève and hồi quy quá trình Gauss. Strict is ngặt (dừng ngặt), never chặt. The kernel of a Mercer expansion is nhân; hạch stays for the kernels of machine learning, as in the registry form hồi quy ridge hạch.

| English | Vietnamese |
|---|---|
| squared exponential covariance; periodic covariance; Hurst index | hiệp phương sai mũ bình phương; hiệp phương sai tuần hoàn; chỉ số Hurst |
| pivot (Cholesky); angular frequency; corner (of a graph) | phần tử trụ; tần số góc; điểm góc |
| continuous in probability; cosine transform; Dini's theorem | liên tục theo xác suất; biến đổi cosin; định lý Dini |
| quasi-Newton descent; outlier; held-out months | phương pháp giảm tựa Newton; giá trị ngoại lai; các tháng để riêng ra |

P4 Chapter 10 (the construction of Brownian motion) chose these words. The registry gives bản sửa đổi của một quá trình, các quá trình không phân biệt được, định lý Kolmogorov-Chentsov, chuỗi Wiener and chuyển động Brown d chiều. A sharp exponent is số mũ tối ưu.

| English | Vietnamese |
|---|---|
| Brownian sheet; random field; fractional Brownian motion | tấm Brown; trường ngẫu nhiên; chuyển động Brown phân thứ |
| stationary Ornstein-Uhlenbeck process; centred; planar Brownian motion | quá trình Ornstein-Uhlenbeck dừng; quy tâm; chuyển động Brown phẳng |
| dyadic Hölder quotient; chain (of a proof); regular modifications | thương Hölder nhị phân; chuỗi; bản sửa đổi chính quy |
| section (of the sheet); slab; fast sine transform | lát cắt; lớp; biến đổi sin nhanh |
| step function; string with fixed ends; pre-Brownian motion | hàm bậc thang; sợi dây có hai đầu cố định; chuyển động tiền Brown |

P4 Chapter 11 (path properties of Brownian motion) chose these words. The registry gives định lý môđun liên tục Lévy, luật 0-1 Blumenthal, điểm tăng and tập không điểm của chuyển động Brown. Strict is ngặt, as in Chapter 9; a null event is biến cố không đáng kể and fair signs are dấu cân đối, as elsewhere in the audit.

| English | Vietnamese |
|---|---|
| strict local maximum; point of decrease; sign change; nowhere monotone | cực đại địa phương ngặt; điểm giảm; lần đổi dấu; không đâu đơn điệu |
| lôgarithmic clock; double lôgarithm; local law of the iterated lôgarithm | đồng hồ lôgarit; lôgarit kép; luật lôgarit lặp địa phương |
| germ σ-algebra; right limit of the filtration; exceptional times | σ-đại số mầm; giới hạn phải của bộ lọc; thời điểm ngoại lệ |
| grid times; mesh (of a grid); seed; Go test | thời điểm lưới; bước lưới; hạt giống; phép thử Go |

P4 Chapter 12 (martingales in continuous time) chose these words. The registry gives martingale thời gian liên tục, bộ lọc liên tục phải, các điều kiện thông thường, quỹ đạo càdlàg, nguyên lý phản xạ cho chuyển động Brown, luật arcsin and công thức Dynkin. A mean exit time is thời gian thoát trung bình, since a mean is a length of time, as in Chapter 3. "Has no zero in" is không triệt tiêu trong, which avoids "không có không điểm".

| English | Vietnamese |
|---|---|
| natural filtration; past of a stopping time | bộ lọc tự nhiên; quá khứ của một thời điểm dừng |
| exponential martingale; exponential bound | martingale mũ; cận mũ |
| exit probability; last zero; zero set | xác suất thoát; không điểm cuối cùng; tập không điểm |
| perfect set; derivative under the integral | tập hoàn hảo; lấy đạo hàm dưới dấu tích phân |
| bridge step; end value; round trip | bước cầu; giá trị cuối; chuyến khứ hồi |
| transience (of Brownian motion); annulus | tính tạm thời; hình vành khăn |
| exit point; regular boundary point | điểm thoát; điểm biên chính quy |

P4 Chapter 13 (Donsker's invariance principle) chose these words. The registry gives nguyên lý bất biến Donsker, phép nhúng Skorokhod and luật lôgarit lặp. The mapping theorem of weak convergence is định lý ánh xạ liên tục; the mapping theorem of Chapter 5, on Poisson processes, is định lý ánh xạ. A logarithmic scale is thang lôgarit, as in the other volumes.

| English | Vietnamese |
|---|---|
| rescaled walk; polygon; edge (of its graph) | bước ngẫu nhiên co giãn; đường gấp khúc; đoạn |
| functional; uniformly small modulus | phiếm hàm; môđun nhỏ đều |
| rise (of a walk); look (at the data) | đoạn đi lên; lần nhìn |
| empirical process; confidence band | quá trình thực nghiệm; dải tin cậy |
| jointly normal; invariant under rotations; sector | có phân phối chuẩn đồng thời; bất biến dưới các phép quay; hình quạt |
| absolutely continuous path; trapezoid rule | quỹ đạo liên tục tuyệt đối; công thức hình thang |
| behind (in a game); reading task | bị dẫn; bài tập đọc tài liệu |

### 5.6 Category theory (F6)

The F6 front matter chose these words. The registry has no category theory concepts yet. When the F6 chapters make some of them registry concepts, the registry term rules.

| English | Vietnamese |
|---|---|
| category, object, morphism | phạm trù, vật, cấu xạ |
| functor, endofunctor | hàm tử, tự hàm tử |
| natural transformation, natural isomorphism | phép biến đổi tự nhiên, đẳng cấu tự nhiên |
| full, faithful | đầy, trung thành |
| equivalence of categories, skeleton | tương đương phạm trù, khung (the registry term; the front matter first had bộ khung) |
| opposite category | phạm trù đối |
| monomorphism, epimorphism | đơn cấu, toàn cấu |
| universal property | tính chất phổ dụng |
| representable | biểu diễn được |
| limit, colimit | giới hạn, đối giới hạn |
| coproduct, biproduct | đối tích, song tích |
| equalizer, coequalizer | bộ cân bằng, bộ đối cân bằng |
| pullback, pushout | tích thớ, đối tích thớ |
| initial object, terminal object | vật đầu, vật cuối |
| diagram chase | săn biểu đồ |
| adjunction, left adjoint, right adjoint | phép liên hợp, liên hợp trái, liên hợp phải |
| unit, counit (of an adjunction) | đơn vị, đối đơn vị |
| adjoint functor theorem | định lý hàm tử liên hợp |
| monad, monadic | đơn tử, có tính đơn tử |
| additive category, abelian category | phạm trù cộng tính, phạm trù abel |
| five lemma, snake lemma | bổ đề năm, bổ đề con rắn |
| monoidal category | phạm trù monoidal (not phạm trù vị nhóm, which reads as the category of monoids) |
| cartesian closed | đóng Descartes |
| Kan extension | mở rộng Kan |
| presheaf, sheaf, stalk | tiền bó, bó, thớ |
| sheafify, sheafification | bó hóa, phép bó hóa |
| étalé space | không gian étalé |
| braided, rigid (monoidal category) | bện, cứng |
| string diagram | biểu đồ dây |
| derived functor, derived category | hàm tử dẫn xuất, phạm trù dẫn xuất |
| classifying topos, internal logic | topos phân loại, logic nội tại |
| cardinal (number) | bản số |

F6 Chapter 1 (Categories) chose these words. The registry gives grupoit (groupoid), vị nhóm (monoid), tiền thứ tự, phạm trù con đầy, đơn cấu chẻ, toàn cấu chẻ, tập hom and phạm trù lát cắt.

| English | Vietnamese |
|---|---|
| identity morphism | cấu xạ đồng nhất |
| composite, to compose (morphisms) | hợp thành, phép hợp thành |
| composable | hợp thành được |
| thin category | phạm trù mỏng |
| parallel pair | cặp song song |
| test object | vật thử |
| split (verb, adjective) | chẻ ra |
| core (of a category) | lõi |
| fundamental groupoid | grupoit cơ bản |
| concrete category | phạm trù cụ thể |
| underlying set, underlying map | tập nền, ánh xạ nền |
| forgetful functor | hàm tử quên |
| pointed space, pointed map | không gian có điểm gốc, ánh xạ giữ điểm gốc |
| indiscrete space | không gian thô |
| semigroup | nửa nhóm |
| free product with amalgamation | tích tự do hợp nhất |
| Grothendieck universe | vũ trụ Grothendieck |
| evaluation (at a point) | phép lấy giá trị |

F6 Chapter 2 (Functors and natural transformations) chose these words. The registry gives hàm tử, hàm tử quên, hàm tử tự do, hàm tử phản biến, hàm tử Hom, hàm tử trung thành, hàm tử đầy, hàm tử đầy đủ và trung thành, phép biến đổi tự nhiên, đẳng cấu tự nhiên, phạm trù hàm tử, phép hợp thành ngang and phạm trù các phạm trù nhỏ.

| English | Vietnamese |
|---|---|
| covariant | hiệp biến |
| bifunctor, functor of two variables | song hàm tử, hàm tử hai biến |
| partial functor | hàm tử riêng phần |
| identity functor, constant functor | hàm tử đồng nhất, hàm tử hằng |
| component (of a natural transformation) | thành phần |
| naturality, naturality square | tính tự nhiên, hình vuông tự nhiên |
| vertical composite, horizontal composite | hợp thành dọc, hợp thành ngang |
| whiskering | phép ghép râu |
| interchange law | luật hoán đổi |
| identity transformation | phép biến đổi đồng nhất |
| direct image, inverse image | ảnh trực tiếp, nghịch ảnh |
| G-set, equivariant map | G-tập, ánh xạ đẳng biến |
| isomorphism of categories | đẳng cấu phạm trù |
| discrete category, 2-category | phạm trù rời rạc, 2-phạm trù |

F6 Chapter 3 (Equivalences of categories) chose these words. The registry gives đẳng cấu phạm trù, tương đương phạm trù (with the form các phạm trù tương đương for "equivalent categories"), toàn ánh cốt yếu, phạm trù khung, khung and tương đương đối ngẫu.

| English | Vietnamese |
|---|---|
| inverse equivalence | tương đương nghịch đảo |
| unit, counit (of an equivalence) | đơn vị, đối đơn vị |
| adjoint equivalence | tương đương liên hợp |
| criterion (for an equivalence) | tiêu chuẩn |
| essential surjectivity | tính toàn ánh cốt yếu |
| (a class of) isomorphic objects | lớp các vật đẳng cấu với nhau |
| axiom of global choice | tiên đề chọn toàn cục |
| reflect (isomorphisms) | phản ánh |
| principle of invariance | nguyên lý bất biến |
| order isomorphism | đẳng cấu thứ tự |
| chain | xích |
| pointed set | tập có điểm gốc |
| Boolean ring, symmetric difference | vành Boole, hiệu đối xứng |
| commutative C*-algebra with a unit | C*-đại số giao hoán có đơn vị |
| Stone, Gelfand, Pontryagin duality | đối ngẫu Stone, đối ngẫu Gelfand, đối ngẫu Pontryagin |
| Galois correspondence | tương ứng Galois |
| category of arrows | phạm trù các mũi tên |
| representable functor, adjoint functor | hàm tử biểu diễn được, hàm tử liên hợp |
| presheaf | tiền bó |
| singleton map $x \mapsto \{x\}$ | ánh xạ tập một phần tử (not đơn tử, which is monad) |
| reflects isomorphisms | phản ánh đẳng cấu |
| conjugation (in a group) | phép liên hợp (as in A3; adjunction also reads phép liên hợp, and the context tells them apart) |
| character group | nhóm các đặc trưng |

F6 Chapter 4 (The Yoneda lemma) chose these words. The registry gives tiền bó, hàm tử biểu diễn được (biểu diễn được), bổ đề Yoneda, phép nhúng Yoneda, phần tử phổ dụng, tính chất phổ dụng and phạm trù các phần tử.

| English | Vietnamese |
|---|---|
| morphism of presheaves | cấu xạ tiền bó |
| representing object | vật biểu diễn |
| Yoneda map | ánh xạ Yoneda |
| universal arrow | mũi tên phổ dụng |
| down-set, down-set embedding | tập dưới, phép nhúng tập dưới |
| locally small | nhỏ địa phương |
| proper class | lớp thực sự |
| test element, test map | phần tử thử, ánh xạ thử |
| action groupoid | grupoit tác động |
| right action, left/right multiplication | tác động phải, phép nhân trái/phải |
| regular representation | biểu diễn chính quy |
| directed graph, vertex, edge, loop, ends | đồ thị có hướng, đỉnh, cạnh, khuyên, đầu mút |
| cycle (of a permutation) | chu trình (xích is chain) |
| word (a string of letters) | xâu |
| covariant form | dạng hiệp biến |
| enriched category, linear category | phạm trù làm giàu, phạm trù tuyến tính |
| functor of points | hàm tử các điểm |
| gluing condition | điều kiện dán |
| respects (maps) | tương thích với |
| Talk about it (exercise heading) | Cùng trao đổi, as in F6 Chapters 1 to 3 |

F6 Chapter 5 (Limits and colimits) chose these words. The registry gives vật cuối, vật đầu (it first had đối tượng cuối, đối tượng đầu; F6 says vật for object), tích trong một phạm trù, đối tích, bộ cân bằng, bộ đối cân bằng (as in the table above; it first had cái cân bằng, đối cân bằng), hình vuông tích thớ, hình vuông đối tích thớ (with the forms tích thớ, đối tích thớ), biểu đồ trong một phạm trù, nón trên một biểu đồ, đối nón trên một biểu đồ, giới hạn của một biểu đồ, đối giới hạn của một biểu đồ, phạm trù đầy đủ, phạm trù đối đầy đủ, bảo toàn giới hạn, tạo giới hạn, phạm trù lọc and đối giới hạn lọc.

| English | Vietnamese |
|---|---|
| pullback, fibre product, pushout | tích thớ, tích thớ, đối tích thớ |
| to pull back (along $f$) | kéo lùi (theo $f$), as in G4 |
| pasting lemma | bổ đề dán |
| span, cospan | span, cospan (kept in English) |
| shape (of a diagram), index category | hình dạng, phạm trù chỉ số |
| apex, legs (of a cone) | đỉnh, cạnh |
| limiting cone, terminal cone | nón giới hạn, nón cuối |
| morphism of cones, isomorphism of cones | cấu xạ giữa các nón, đẳng cấu giữa các nón |
| coproduct injection; subset inclusion | phép nhúng; phép bao hàm |
| factor through, factorization | phân tích qua, phép phân tích |
| compatible family | họ tương thích |
| reflects, creates (limits) | phản ánh, tạo (giới hạn) |
| constant functor, diagonal functor | hàm tử hằng, hàm tử đường chéo |
| complete lattice, greatest lower bound | dàn đầy đủ, cận dưới lớn nhất |
| tower, inverse limit, direct limit | tháp, giới hạn ngược, giới hạn thuận |
| free product, amalgamated over $H$ | tích tự do, hợp nhất trên $H$ |
| normal closure | bao đóng chuẩn tắc |
| Prüfer group | nhóm Prüfer |
| germ | mầm |
| compactly generated | sinh compact |
| restriction (of a function to an open set) | thu hẹp, as in the registry |
| union-find | union-find (kept in English) |

F6 Chapter 6 (Adjunctions) chose these words. The registry gives phép liên hợp, liên hợp trái, liên hợp phải, đơn vị của phép liên hợp, đối đơn vị của phép liên hợp, các đẳng thức tam giác, mũi tên phổ dụng, phạm trù con phản xạ, liên thông Galois (connection is liên thông, as in G4) and tương đương liên hợp.

| English | Vietnamese |
|---|---|
| hom-set | tập hom, as in F6 Chapters 1 to 4 (Chapter 6 now follows this too) |
| transpose (under an adjunction) | chuyển vị |
| free object, underlying set | vật tự do, tập nền |
| monoid, free monoid, reduced word, empty word | vị nhóm, vị nhóm tự do, từ rút gọn, từ rỗng |
| concatenation | phép ghép nối |
| locally small, proper class | nhỏ địa phương, lớp thực sự |
| inclusion functor | hàm tử bao hàm |
| discrete functor, indiscrete functor | hàm tử rời rạc, hàm tử thô |
| exponential (object), exponential law, currying | lũy thừa, luật mũ, phép currying |
| unit of a ring (invertible element) | phần tử khả nghịch, to keep it apart from đơn vị of an adjunction |
| group ring, Laurent polynomials | vành nhóm, đa thức Laurent |
| commutator subgroup | nhóm con hoán tử |
| direct image, inverse image | ảnh trực tiếp, nghịch ảnh, as in F6 Chapter 2 |
| reflector, reflection | hàm tử phản xạ, phản xạ |
| Hausdorff reflection, torsion-free quotient | phản xạ Hausdorff, thương không xoắn |
| locally path-connected, locally compact Hausdorff | liên thông đường địa phương, Hausdorff compact địa phương |
| lower adjoint, upper adjoint | liên hợp dưới, liên hợp trên |
| closure operator, closed element, extensive | toán tử bao đóng, phần tử đóng, có tính mở rộng |
| floor, ceiling | phần nguyên, phần nguyên trên |
| opposite poset, order isomorphism, anti-isomorphic | tập sắp thứ tự đối, đẳng cấu thứ tự, phản đẳng cấu |
| polarity | phép đối cực |
| radical ideal, vanishing ideal, zero set | iđêan căn, iđêan triệt tiêu, tập không điểm |
| fixed field, intermediate field | trường cố định, trường trung gian |
| adjoint functor theorem, solution set condition | định lý hàm tử liên hợp, điều kiện tập nghiệm |
| inverse equivalence, fixed objects | tương đương nghịch đảo, các vật cố định |
| monad, Kan extension | đơn tử, mở rộng Kan |
| quantifier, substitution, comprehension | lượng từ, phép thế, tiên đề tách |
| cofinite topology, line with two origins | tôpô đối hữu hạn, đường thẳng có hai gốc |

F6 Chapter 7 (The adjoint functor theorems) chose these words. The registry gives tập đầu yếu, phạm trù dấu phẩy, điều kiện tập nghiệm, định lý hàm tử liên hợp tổng quát, vật con, phạm trù lũy thừa tốt, tập đối tách, vật đối tách and định lý hàm tử liên hợp đặc biệt.

| English | Vietnamese |
|---|---|
| ordinal, truncation (of Ord^op) | số thứ tự, phần cắt |
| obstruction | vật cản |
| cone, leg (of a cone), limit cone, cone condition | nón, cạnh (as in F6 Chapter 5), nón giới hạn, điều kiện nón |
| diagram, Hasse diagram | biểu đồ, biểu đồ Hasse, as in F6 Chapter 5 |
| complete Boolean algebra, complete homomorphism, complete subalgebra | đại số Boole đầy đủ, đồng cấu đầy đủ, đại số con đầy đủ |
| meet, join (in a poset) | cận dưới lớn nhất, cận trên nhỏ nhất |
| joint equalizer | bộ cân bằng chung |
| weakly terminal set, cocomplete | tập cuối yếu, đối đầy đủ |
| underlying object | vật nền |
| representing object, universal element, test for representability | vật biểu diễn, phần tử phổ dụng, tiêu chuẩn biểu diễn được |
| generating pair, generators and relations | cặp sinh, phần tử sinh và hệ thức |
| word problem, normal form | bài toán từ, dạng chuẩn |
| infinitary operations | phép toán vô hạn ngôi |
| indiscrete space, Sierpiński space | không gian thô, không gian Sierpiński |
| subspace topology, final topology | tôpô con, tôpô cuối |
| clopen, regular open set | vừa đóng vừa mở, tập mở chính quy |
| Stone-Čech compactification, Tychonoff's theorem | compact hóa Stone-Čech, định lý Tychonoff |
| Stonean space, extremally disconnected | không gian Stonean, không liên thông cực trị |
| pointed connected CW complexes, wedge, homotopy category | các phức CW liên thông có điểm gốc, tổng nêm, phạm trù đồng luân |
| odometer | đồng hồ đo đường |
| a priori | thoạt nhìn |

F6 Chapter 8 (Monads and their algebras) chose these words. The registry gives đơn tử, đối đơn tử, đại số trên một đơn tử, phạm trù Kleisli, phạm trù Eilenberg-Moore, hàm tử so sánh, bộ đối cân bằng chẻ, hàm tử đơn tử and định lý đơn tử của Beck.

| English | Vietnamese |
| --- | --- |
| monad, comonad (bold) | đơn tử, đối đơn tử (registry) |
| algebra for a monad (bold "algebra"), monadic (bold) | **đại số** (form of đại số trên một đơn tử), **có tính đơn tử** (form of hàm tử đơn tử) |
| Beck's theorem (bold) | định lý Beck (form of định lý đơn tử của Beck) |
| endofunctor, monoid object | tự hàm tử, vật vị nhóm |
| multiplication, unit (of a monad) | phép nhân, đơn vị |
| unit laws, associative law, left / right unit law | các luật đơn vị, luật kết hợp, luật đơn vị trái / phải |
| counit laws, coassociative law, coalgebra | các luật đối đơn vị, luật đối kết hợp, đối đại số |
| list monad, power set monad, maybe monad, action monad, identity monad | đơn tử danh sách, đơn tử tập lũy thừa, đơn tử maybe (the English name is kept), đơn tử tác động, đơn tử đồng nhất |
| state monad, writer monad, reader monad, continuation monad, ultrafilter monad | đơn tử trạng thái, đơn tử ghi, đơn tử đọc, đơn tử tiếp nối, đơn tử siêu lọc |
| flatten, flattening, word of words, letter | làm phẳng, phép làm phẳng, từ gồm các từ, chữ cái |
| cut point, gap, outer / inner level | điểm cắt, khe, tầng ngoài / tầng trong |
| structure map, free algebra, morphism of algebras | ánh xạ cấu trúc, đại số tự do, cấu xạ đại số |
| Kleisli composition, Kleisli arrow | hợp thành Kleisli, mũi tên Kleisli |
| Kleisli is initial, Eilenberg-Moore is terminal | Kleisli là đầu, Eilenberg-Moore là cuối |
| G-split pair, split idempotent, free presentation | cặp $G$-chẻ, lũy đẳng chẻ, phép trình bày tự do |
| section, retraction (of a split epi or mono) | lát cắt, phép co rút (as F6 Chapter 1) |
| pointed set, indiscrete space, underlying set | tập có điểm gốc, không gian thô, tập nền (as F6 Chapters 1 to 7) |
| complete lattice, free complete join-semilattice | dàn đầy đủ, nửa dàn trên đầy đủ tự do |
| principal ultrafilter, filter base, ultrafilter lemma | siêu lọc chính, cơ sở lọc, bổ đề siêu lọc |
| formal product / join / limit, arity | tích / hợp / giới hạn hình thức, số ngôi |
| effects (of programs), functional programming, instance search | hiệu ứng, lập trình hàm, tìm kiếm thể hiện |
| strength (Moggi) | độ mạnh (strength) |
| standard construction, triple (old names of a monad) | “cấu trúc chuẩn”, “bộ ba” |

F6 Chapter 9 (additive and abelian categories) chose these words. The registry gives vật không, cấu xạ không, phạm trù tiền cộng tính, song tích, phạm trù cộng tính, hàm tử cộng tính, hạt nhân của cấu xạ, đối hạt nhân, đối ảnh, phạm trù abel, hàm tử khớp trái, hàm tử khớp phải, hàm tử khớp, săn biểu đồ and định lý nhúng Freyd-Mitchell.

| English | Vietnamese |
|---|---|
| pointed set; base point | tập có điểm gốc; điểm gốc |
| zero map; zero ring; zero module | ánh xạ không; vành không; môđun không |
| matrix of morphisms; entry | ma trận các cấu xạ; phần tử (của ma trận) |
| diagonal; codiagonal | ánh xạ đường chéo; ánh xạ đối đường chéo |
| normal mono, normal epi | đơn cấu chuẩn tắc, toàn cấu chuẩn tắc |
| connecting map; connecting homomorphism | ánh xạ nối; đồng cấu nối |
| three by three lemma; short five lemma; splitting lemma | bổ đề chín; bổ đề năm ngắn; bổ đề chẻ ra |
| six-term (exact) sequence | dãy (khớp) sáu số hạng |
| commuting square; commuting ladder | hình vuông giao hoán; cái thang giao hoán |
| element chase; lift | phép săn phần tử; nâng, phần tử nâng |
| full (functor), fullness; faithfulness | đầy, tính đầy; tính trung thành |
| opposite category; constant functor | phạm trù đối; hàm tử hằng |
| injective object; enough injectives | vật nội xạ; đủ vật nội xạ |
| derived functor; resolution; cohomology | hàm tử dẫn xuất; giải thức; đối đồng điều |
| directed set; directed colimit | tập định hướng; đối giới hạn có hướng |
| abelian bicategory; exact category | song phạm trù abel; phạm trù khớp |
| full embedding theorem | định lý nhúng đầy đủ |
| minor (of a matrix); primitive vector; null space | định thức con; vectơ nguyên thủy; không gian null |
| free product; reduced word | tích tự do; từ rút gọn |
| sign map; alternating group | ánh xạ dấu; nhóm thay phiên |
| alternating product | tích đan dấu |
| (figure labels) epi, mono, iso, not onto, free | toàn cấu, đơn cấu, đẳng cấu, không toàn ánh, tự do |

F6 Chapter 10 (monoidal and cartesian closed categories) chose these words. The registry gives phạm trù monoidal, vật đơn vị, định lý nhất quán, hàm tử monoidal (lỏng, mạnh), phạm trù monoidal bện, phép bện, phạm trù monoidal đối xứng, vật vị nhóm, phạm trù monoidal đóng, hom trong, phạm trù đóng Descartes and vật lũy thừa. The evaluation map is ánh xạ lấy giá trị, as in Chapter 6 and in the registry entry of G1.

| English | Vietnamese |
|---|---|
| associator; left unitor, right unitor | phép kết hợp; phép đơn vị trái, phép đơn vị phải |
| monoidal product; pure tensor | tích monoidal; tensor thuần |
| bracketing; right bracketed word; rebracket | cách đặt dấu ngoặc; từ đặt ngoặc về bên phải; đặt lại dấu ngoặc |
| formal morphism; word; measure (of a word) | cấu xạ hình thức; từ; độ đo |
| long path, short path; top path, bottom path | đường đi dài, đường đi ngắn; đường trên, đường dưới |
| swap | phép đổi chỗ |
| interchange law; horizontal composite | luật hoán đổi; hợp thành ngang |
| graded vector space; homogeneous; degree; sign rule | không gian vectơ phân bậc; thuần nhất; bậc; quy tắc dấu |
| signed permutation matrix; Kronecker order | ma trận hoán vị có dấu; thứ tự Kronecker |
| strand; braid group; string diagram | sợi; nhóm bện; biểu đồ dây |
| discrete category; free monoidal category | phạm trù rời rạc; phạm trù monoidal tự do |
| topological monoid; biadditive; list monad | vị nhóm tôpô; song cộng tính; đơn tử danh sách |
| curried form; currying, uncurrying | dạng curry; phép currying, uncurrying |
| exponential law; exponentiable | luật mũ; có lũy thừa, lũy thừa hóa được |
| compactly generated; bouquet of circles | sinh compact; bó đường tròn |
| enriched category | phạm trù làm giàu |
| typing judgement; base type; type former | phán đoán định kiểu; kiểu cơ sở; phép tạo kiểu |
| application; substitution; internal language | phép áp dụng; phép thế; ngôn ngữ nội tại |
| proof term (registry); term | hạng thức chứng minh; số hạng |

F6 Chapter 11 (Kan extensions) chose these words. The registry gives mở rộng Kan trái, mở rộng Kan phải, mở rộng Kan theo điểm, định lý trù mật and đối mút.

| English | Vietnamese |
|---|---|
| Kan extension; Lan, Ran (in math); absolute Kan extension | mở rộng Kan; Lan, Ran; mở rộng Kan tuyệt đối |
| restriction along $K$; precomposition | thu hẹp dọc theo $K$; hợp thành trước |
| induced G-set, coinduced G-set; induction | $G$-tập cảm sinh, $G$-tập đối cảm sinh; phép cảm sinh |
| induced representation; Frobenius reciprocity | biểu diễn cảm sinh; luật thuận nghịch Frobenius |
| equivariant map; free G-set; trivial action; right G-set | ánh xạ đẳng biến; $G$-tập tự do; tác động tầm thường; $G$-tập phải |
| up to (a relation); up to isomorphism | lấy thương theo; sai khác một đẳng cấu |
| coproduct injection, coprojection; subset inclusion | phép nhúng; phép bao hàm (as in F6 Chapter 5) |
| end, coend; wedge, cowedge; universal cowedge | mút, đối mút; nêm, đối nêm; đối nêm phổ dụng |
| dinatural; balanced product | song tự nhiên; tích cân bằng |
| dense; codensity | trù mật; đối trù mật |
| Yoneda extension; covariant Yoneda lemma | mở rộng Yoneda; bổ đề Yoneda hiệp biến |
| cocompletion; free cocompletion; locally presentable category | đối đầy đủ hóa; đối đầy đủ hóa tự do; phạm trù trình bày được địa phương |
| nerve; realization; geometric realization | thần kinh; hiện thực hóa; hiện thực hình học |
| simplicial set; simplex category; standard n-simplex; singular complex | tập đơn hình; phạm trù đơn hình; $n$-đơn hình chuẩn; phức kỳ dị |
| faces, degeneracies; loop (at a point) | các mặt, các suy biến; vòng |
| full subposet; permutation module | tập sắp thứ tự bộ phận con đầy; môđun hoán vị |
| cone point, apex; compatible family | đỉnh nón, đỉnh; họ tương thích |

F6 Chapter 12 (presheaves and sheaves) chose these words. The registry gives phạm trù các tập mở, lát cắt của tiền bó, ánh xạ thu hẹp, bó, tiên đề dán, thớ, mầm, không gian étalé, bó hằng, bó hằng địa phương, bó hóa, bó chọc trời, ảnh trực tiếp của bó and ảnh ngược của bó. The registry vi of restriction-map was ánh xạ hạn chế; it now says ánh xạ thu hẹp, as the rule for restriction asks.

| English | Vietnamese |
|---|---|
| span space; span of sets | không gian span; span tập hợp |
| cover; empty cover; basic open set | phủ; phủ rỗng; tập mở cơ sở |
| compatible family; agree on overlaps; locality | họ tương thích; trùng nhau trên các phần giao; tính địa phương |
| sheet (of an étalé space); lift (of an arc); lift (of a path) | tầng; phần nâng; phép nâng |
| presheaf quotient; presheaf cokernel; sheaf cohomology | tiền bó thương; đối hạt nhân tiền bó; đối đồng điều bó |
| helix; open arc; winding number | đường xoắn ốc; cung mở; số vòng quấn |
| index category; filtered category; forgetful functor | phạm trù chỉ số; phạm trù lọc; hàm tử quên |
| push forward; pull back; double colimit | đẩy tới; kéo lùi; đối giới hạn kép |
| coherent sheaves; schemes; spectral sequence | bó mạch lạc; lược đồ; dãy phổ |
| unit (of a ring); proper ideal; ring homomorphism | phần tử khả nghịch; iđêan thực sự; đồng cấu vành |
| Talk about it | Cùng trao đổi |

F6 Chapter 13 (category theory in Mathlib) chose these words. Lean names, tactic names and file paths stay in English. The words for the Lean side follow vi F7: lớp kiểu, thể hiện, hạng thức, ép kiểu, tactic. Bundled is đóng gói, and the carrier of a bundled object is kiểu nền in every file. Sections of a functor into types are lát cắt, as in Chapter 12.

| English | Vietnamese |
|---|---|
| bundled; semi-bundled; unbundled | đóng gói; nửa đóng gói; không đóng gói |
| carrier; instance; type class | kiểu nền; thể hiện; lớp kiểu |
| coercion; conversion; proof term | ép kiểu; phép chuyển đổi; hạng thức chứng minh |
| namespace; declaration; attribute; abbreviation | không gian tên; khai báo; thuộc tính; viết tắt |
| wrapper; wrap; unwrap | lớp bọc; bọc; gỡ lớp bọc |
| default proof; auto-param; rule set | chứng minh mặc định; tham số tự động; bộ luật |
| extensionality lemmas; imports | các bổ đề tính ngoại diên; các lệnh nhập |
| at the version the book pins | ở phiên bản Mathlib mà cuốn sách dùng |
| lives in (a universe); locally small | sống trong; nhỏ địa phương |
| lift (in a lifting property) | cấu xạ nâng |
| monadic adjunction; free group adjunction | phép liên hợp có tính đơn tử; phép liên hợp nhóm tự do |
| residues modulo 4; reduction modulo 2 | số dư modulo 4; rút gọn modulo 2 |
| front matter | phần đầu tập |

### 5.7 Modules (A6)

The A6 front matter chose these words. They are not registry concepts. When the A6 chapters make some of them registry concepts, the registry term rules.

| English | Vietnamese |
|---|---|
| chase (a diagram) | săn biểu đồ, as in F6 |
| right exact, left exact | khớp phải, khớp trái |
| free resolution, projective resolution | giải thức tự do, giải thức xạ ảnh |
| Smith normal form, Hermite normal form | dạng chuẩn Smith, dạng chuẩn Hermite |
| invariant factor, elementary divisor | nhân tử bất biến, ước sơ cấp |
| socle | đế |
| localization | phép địa phương hóa |
| critical group | nhóm tới hạn |
| Prüfer group | nhóm Prüfer |
| tensor-Hom adjunction | phép liên hợp tensor-Hom |
| Brauer group, quaternion algebra | nhóm Brauer, đại số quaternion |
| cyclic algebra, crossed product | đại số cyclic, tích chéo |
| double centralizer theorem | định lý tâm hóa tử kép |
| Jacobson density theorem | định lý trù mật của Jacobson |
| Frobenius reciprocity, induced representation | luật thuận nghịch Frobenius, biểu diễn cảm sinh |
| polynomial identity | đồng nhất thức đa thức |
| universal enveloping algebra, highest weight | đại số bao phổ dụng, trọng cao nhất |

A6 Chapter 1 chose these words. They are not registry concepts.

| English | Vietnamese |
|---|---|
| commutant, double commutant | tâm hóa tử, tâm hóa tử kép |
| lattice (of submodules) | dàn |
| indecomposable | không phân tích được |
| dimension vector (of a quiver representation) | vectơ số chiều |
| Kronecker quiver, loop quiver | quiver Kronecker, quiver khuyên |
| Dynkin diagram | sơ đồ Dynkin |
| matrix unit | ma trận đơn vị cơ sở, as in A2 |
| anti-diagonal | đường chéo phụ |
| exchange lemma | bổ đề trao đổi |
| triangular ring | vành tam giác |
| rank normal form | dạng chuẩn hạng |
| simultaneous conjugation | phép liên hợp đồng thời |

A6 Chapter 2 chose these words. The registry gives phức xích, đồng cấu nối, mở rộng môđun, bổ đề năm, bổ đề con rắn, đồng điều của phức, chỉ số của ánh xạ, dãy khớp ngắn and dãy khớp chẻ ra.

| English | Vietnamese |
|---|---|
| term (of a sequence) | số hạng |
| composite (map) | ánh xạ hợp |
| connecting map (not bold) | ánh xạ nối |
| a splitting (the map $s$) | một phép chẻ |
| splitting lemma | bổ đề chẻ ra |
| short five lemma, four lemma | bổ đề năm ngắn, bổ đề bốn |
| lift (verb), a lift (noun) | nâng, phần tử nâng |
| map of short exact sequences | ánh xạ giữa các dãy khớp ngắn |
| vertical maps | các ánh xạ dọc |
| chain map, boundary map | ánh xạ xích, ánh xạ biên |
| Baer sum, antidiagonal (subgroup $\{(a, -a)\}$) | tổng Baer, phản đường chéo |
| alternating product | tích đan dấu |
| Betti number | số Betti |
| up to equivalence | sai khác tương đương |

A6 Chapter 3 chose these words. The registry gives môđun xạ ảnh, môđun tự do ổn định, giải thức xạ ảnh and phức Koszul.

| English | Vietnamese |
|---|---|
| presentation, finitely presented | trình bày, có trình bày hữu hạn (as in A4 Chapter 8) |
| generator, relation (of a presentation) | phần tử sinh, quan hệ |
| preimage (of an element) | nghịch ảnh (as in A4) |
| inclusion, projection (of a direct sum) | phép nhúng, phép chiếu |
| matrix unit | ma trận đơn vị cơ sở |
| projectivity, freeness | tính xạ ảnh, tính tự do |
| column module | môđun cột |
| lift (noun) | ánh xạ nâng |
| augmentation (map $\varepsilon$) | ánh xạ bổ sung |
| free resolution, to resolve a module | giải thức tự do, dựng giải thức cho một môđun |
| invariant basis number | số cơ sở bất biến |
| exterior power | lũy thừa ngoài |
| Steinitz's theorem | định lý Steinitz |
| unimodular row | hàng unimodular |
| hairy ball theorem | định lý quả cầu lông |
| projective dimension, derived functor | chiều xạ ảnh, hàm tử dẫn xuất |
| syzygy theorem | định lý syzygy |
| flat | phẳng |

A6 Chapter 4 chose these words. The registry gives dạng chuẩn Hermite, nhóm tới hạn and bắn chip (with the form bắn for "fire"), and trị riêng and đa thức monic, as in A2 and A4.

| English | Vietnamese |
|---|---|
| row move, column move | phép biến đổi hàng, phép biến đổi cột |
| minor | định thức con |
| relation matrix | ma trận quan hệ |
| lattice (a subgroup of $\mathbb{Z}^n$), sublattice | dàn, dàn con |
| staircase (shape), pivot column | dạng bậc thang, cột trụ |
| circulant (matrix) | ma trận tuần hoàn |
| reduced Laplacian | ma trận Laplace rút gọn |
| configuration, stable, stabilization | cấu hình, ổn định, phép ổn định hóa |
| sink (vertex $q$) | đỉnh hút |
| sandpile | đống cát |
| recurrent configuration | cấu hình hồi quy |
| burning test | phép thử đốt cháy |
| abelian property | tính chất abel |
| rational form, Jordan form | dạng hữu tỉ, dạng Jordan (as in A4 Chapter 10) |
| shift operator | toán tử dịch chuyển |
| Lucas numbers | số Lucas |

A6 Chapter 5 chose these words. The registry gives ánh xạ cân bằng, tích tensor của các môđun, mở rộng vô hướng, đổi vành cơ sở (base change; "đổi cơ sở" stays change of basis), $R$-đại số, tích tensor của các đại số, đại số nhóm and ước của không.

| English | Vietnamese |
|---|---|
| additive in each variable | cộng tính theo từng biến |
| well defined | xác định tốt |
| tensoring, tensor with | phép lấy tích tensor, lấy tích tensor với |
| move (a scalar) across the tensor sign | chuyển (vô hướng) qua dấu tensor |
| formal sum | tổng hình thức |
| tensor map, tensor square | ánh xạ tensor, bình phương tensor |
| opposite ring | vành đối (as in A6 Chapter 1) |
| torsion group, torsion part | nhóm xoắn, phần xoắn |
| divisible group | nhóm chia được |
| direct summand | hạng tử trực tiếp |
| evaluation (at a root) | phép lấy giá trị |
| adjoin, adjoined root | ghép thêm, nghiệm ghép thêm |
| splitting field, number field | trường phân rã, trường số |
| repeated root, conjugate roots | nghiệm bội, nghiệm liên hợp |
| product of fields | tích các trường |
| standard idempotent | phần tử lũy đẳng chuẩn |
| $k$-embedding | phép $k$-nhúng |
| monomial basis | cơ sở đơn thức |
| Kronecker sum | tổng Kronecker |
| shift (in the field algorithm) | độ dịch |
| exact division | phép chia chính xác |
| multilinear algebra, tensor algebra | đại số đa tuyến tính, đại số tensor |
| left adjoint | liên hợp trái |

A6 Chapter 6 (Hom and the tensor-Hom adjunction) chose these words. The registry gives môđun đối ngẫu, phép liên hợp tensor-Hom, môđun cảm sinh, thu hẹp vô hướng (restriction is always thu hẹp, never hạn chế) and trị riêng (not giá trị riêng).

| English | Vietnamese |
|---|---|
| evaluation, evaluation map | phép lấy giá trị, ánh xạ lấy giá trị |
| double dual | song đối ngẫu (as in A2) |
| dual basis, dual map | cơ sở đối ngẫu, ánh xạ đối ngẫu |
| matrix unit $E_{ij}$ | ma trận đơn vị cơ sở |
| projectivity | tính xạ ảnh |
| commutant (of a matrix) | tâm hóa tử |
| invariant factors, elementary divisors | nhân tử bất biến, ước sơ cấp |
| Sylvester equation | phương trình Sylvester |
| induction (of representations), induced character | phép cảm sinh, đặc trưng cảm sinh |
| character group | nhóm các đặc trưng (as in F6) |
| Frobenius reciprocity | luật thuận nghịch Frobenius |
| killed by $2$ | bị $2$ triệt tiêu |
| coordinate maps | các ánh xạ tọa độ |
| along (a ring map) | dọc theo |

A6 Chapter 7 (injective and flat modules, localization) chose these words. The registry gives môđun nội xạ, môđun xạ ảnh, tích tensor của các môđun, vành các thương, tập nhân, phần tử xoắn, iđêan tối đại and bổ đề Zorn.

| English | Vietnamese |
|---|---|
| divisible module | môđun chia được |
| Prüfer group | nhóm Prüfer |
| character module, character module test | môđun đặc trưng, tiêu chuẩn môđun đặc trưng |
| flat module, flatness | môđun phẳng, tính phẳng |
| localized module, localization | môđun địa phương hóa, địa phương hóa |
| Baer's criterion | tiêu chuẩn Baer |
| injective hull, essential extension | bao nội xạ, mở rộng cốt yếu |
| injective resolution | giải thức nội xạ (as giải thức xạ ảnh in A6 Chapter 3) |
| directed union | hợp định hướng (as tập định hướng) |
| pushout | đối tích thớ (as in F6) |
| local ring, local property, local to global | vành địa phương, tính chất địa phương, từ địa phương đến toàn cục |
| Pontryagin duality | đối ngẫu Pontryagin |
| well defined | xác định tốt (as in A6 Chapters 1 to 6) |
| partial extension | phần mở rộng bộ phận |
| transfinite induction | quy nạp siêu hạn |
| support of a module | giá của một môđun |
| tensoring keeps injective maps injective | phép lấy tích tensor bảo toàn các ánh xạ đơn ánh |

A6 Chapter 8 (tensor, symmetric and exterior algebras) chose these words. The registry gives đại số tensor, đại số tự do, đại số đối xứng, iđêan Fitting, đại số Clifford, đại số ngoài, lũy thừa ngoài, ánh xạ thay phiên, dạng toàn phương, ma trận biểu diễn and linh hóa tử.

| English | Vietnamese |
|---|---|
| tensor power, top power | lũy thừa tensor, lũy thừa cao nhất |
| word, letter, empty word | từ, chữ cái, từ rỗng |
| concatenation | phép ghép nối |
| matrix units | ma trận đơn vị cơ sở (as in A2 and A6 Chapter 3) |
| anticommute | phản giao hoán |
| grading | phân bậc |
| Hilbert series | chuỗi Hilbert |
| adjugate, adjugate identity | ma trận phụ hợp, đẳng thức ma trận phụ hợp |
| minor, $r \times r$ minor, ideal of minors | định thức con, định thức con cỡ $r \times r$, iđêan các định thức con |
| kills (a module) | linh hóa |
| onto | toàn ánh |
| the sum telescopes | các số hạng ở giữa triệt tiêu nhau |
| the transfer (from $\mathbb{Q}$) | phép chuyển (từ $\mathbb{Q}$) |
| blade | lưỡi (written “các lưỡi (blade)” where it is defined) |
| even part | phần chẵn |
| central, central idempotent | nằm trong tâm, lũy đẳng nằm trong tâm |
| universal enveloping algebra | đại số bao phổ dụng |
| Koszul complex | phức Koszul |

A6 Chapter 9 (chain conditions, length and the Krull-Schmidt theorem) chose these words. The registry gives môđun Artin, môđun có độ dài hữu hạn, độ dài của môđun, môđun không phân tích được, vành địa phương, định lý Krull-Schmidt, môđun Noether, vành Artin, dãy hợp thành, nhân tử hợp thành, dãy tương đương, vành tự đồng cấu and nhóm Prüfer.

| English | Vietnamese |
|---|---|
| chain, ascending chain, descending chain | dây chuyền, dây chuyền tăng, dây chuyền giảm (as in A4) |
| the chain stops | dây chuyền dừng |
| chain condition | điều kiện dây chuyền |
| left / right Noetherian, left / right Artinian | Noether trái / phải, Artin trái / phải |
| factor (of a chain), simple factors | thương, các thương đơn |
| refinement | dây chuyền làm mịn (as làm mịn in A3) |
| Zassenhaus lemma for modules | bổ đề Zassenhaus cho môđun |
| additive (length) | cộng tính |
| Fitting's lemma, Fitting decomposition | bổ đề Fitting, phân tích Fitting |
| decomposition, decompose | phân tích, cách phân tích |
| split (a module into pieces) | tách thành |
| pieces | các mảnh |
| nilpotent or invertible | lũy linh hoặc khả nghịch |
| non-unit | phần tử không khả nghịch |
| exchange lemma, exchange argument | bổ đề trao đổi, lập luận trao đổi |
| projection along $M'$ | phép chiếu dọc theo $M'$ |
| cancellation | luật giản ước |
| groups with operators | nhóm có toán tử |
| Krull-Schmidt-Azumaya theorem | định lý Krull-Schmidt-Azumaya |
| trial division | phép chia thử |

A6 Chapter 10 (simple and semisimple modules) chose these words. The registry gives môđun đơn, bổ đề Schur, môđun nửa đơn, thành phần đẳng hình, đế, vành nửa đơn, toán tử nửa đơn, môđun của toán tử, đại số nhóm, môđun xạ ảnh and bổ đề Zorn.

| English | Vietnamese |
|---|---|
| semisimplicity, not semisimple | tính nửa đơn, không nửa đơn |
| isotypic decomposition | phân tích đẳng hình |
| type (of a simple summand), of type $S$ | loại, thuộc loại $S$ |
| copies (of a simple module) | bản sao |
| complement, invariant complement | phần bù, phần bù bất biến |
| splits, rings whose modules all split | chẻ ra, các vành mà mọi môđun đều chẻ ra |
| chain (in Zorn's lemma) | xích (other chains stay dây chuyền) |
| algebraically closed field | trường đóng đại số |
| the converse fails | điều ngược lại sai |
| opposite ring, two-sided ideal, center | vành đối, iđêan hai phía, tâm |
| eigenvalue, eigenvector, eigenspace | trị riêng, vectơ riêng, không gian riêng |
| matrix ring, column module | vành ma trận, môđun cột |
| permutation module | môđun hoán vị |
| block diagonal matrix | ma trận chéo khối |
| squarefree, squarefree part (of a polynomial) | không có nhân tử bình phương, phần không có nhân tử bình phương |
| Maschke's theorem, Artin-Wedderburn theorem | định lý Maschke, định lý Artin-Wedderburn |
| complete reducibility | tính hoàn toàn khả quy |
| intertwines | đan xen |
| discrete Fourier transform | biến đổi Fourier rời rạc |
| division algebra | đại số chia |
| roots of unity | căn của đơn vị (as in A5) |
| mod $n$ | modulo $n$ |

A6 Chapter 11 (Artinian rings and the Artin-Wedderburn theorem) chose these words. The registry gives vành đơn, iđêan trái tối tiểu, định lý Artin-Wedderburn, đại số nửa đơn, môđun Artin, lớp liên hợp, đại số nhóm, vành đối, nhóm quaternion, vành nửa đơn, môđun đơn, đại số Weyl and chuyển vị (transposition).

| English | Vietnamese |
|---|---|
| Artinian ring, left Artinian, Artinian condition | vành Artin, vành Artin trái, điều kiện Artin |
| simple algebra, simplicity, minimality | đại số đơn, tính đơn, tính tối tiểu |
| matrix unit $E_{ij}$ | ma trận đơn vị cơ sở |
| row space, row vector, left subspace | không gian hàng, vectơ hàng, không gian con trái |
| left vector space | không gian vectơ trái |
| left / right multiplication | phép nhân trái / phép nhân bên phải (both forms are in A4 and A6) |
| scalar matrices, transpose | ma trận vô hướng, phép chuyển vị |
| commutator | hoán tử |
| order (of a Weyl algebra element) | cấp |
| Wedderburn's theorem, Rieffel's theorem | định lý Wedderburn, định lý Rieffel |
| Brauer's lemma | bổ đề Brauer |
| nilpotent ideal | iđêan lũy linh |
| trivial module, sign module, sign character | môđun tầm thường, môđun dấu, đặc trưng dấu |
| class sum, class sizes | tổng lớp, cỡ của các lớp |
| $3$-cycle | $3$-chu trình |
| orthogonal (central) idempotents, primitive idempotent | các lũy đẳng (tâm) trực giao, lũy đẳng nguyên thủy |
| the sum of squares (formula) | công thức tổng bình phương |
| dihedral group of the square | nhóm nhị diện của hình vuông |
| splitting field, no repeated root | trường phân rã, không có nghiệm bội |
| Lagrange polynomials | đa thức Lagrange |
| residue field | trường thặng dư |
| hypercomplex number system | hệ thống số siêu phức |
| full matrix algebra | đại số ma trận đầy đủ |
| minimum condition, descending chain condition | điều kiện tối tiểu, điều kiện dây chuyền giảm |
| countably infinite dimension | số chiều vô hạn đếm được |

A6 Chapter 12 (the Jacobson radical and Nakayama's lemma) chose these words. The registry gives căn Jacobson, bổ đề Nakayama, iđêan nil, iđêan lũy linh, lũy đẳng nguyên thủy and môđun không phân tích được chính.

| English | Vietnamese |
|---|---|
| maximal left ideal; one-sided ideal; proper ideal | iđêan trái tối đại; iđêan một phía; iđêan thực sự |
| unit, non-unit, invertible | phần tử khả nghịch, phần tử không khả nghịch, khả nghịch |
| left quasi-regular | tựa chính quy trái |
| top of a module ($M/JM$); layer, radical layers; radical series | đỉnh; tầng, các tầng căn; chuỗi căn |
| Loewy length | độ dài Loewy |
| generating set, minimal generating set, finite generation | tập sinh, tập sinh tối tiểu, tính hữu hạn sinh |
| orthogonal idempotents, complete set of orthogonal idempotents | các lũy đẳng trực giao, hệ đầy đủ các lũy đẳng trực giao |
| lift (an idempotent), lifting step, a lift (element) | nâng, bước nâng, lũy đẳng nâng / phần tử nâng |
| error ($a^2 - a$) | sai số |
| killed by $J$ | bị triệt tiêu bởi $J$ |
| triangular ring, strictly upper triangular | vành tam giác, tam giác trên ngặt |
| power series; residue field; annihilator | chuỗi lũy thừa; trường thặng dư; linh hóa tử |
| minimum / maximum condition | điều kiện tối tiểu / điều kiện tối đại |
| trace test; trace; structure constants | phép kiểm tra vết; vết; hằng số cấu trúc |
| constant term; geometric series | hệ số tự do; chuỗi hình học |
| modular representation theory | lý thuyết biểu diễn modular |
| Prüfer group; trivial module | nhóm Prüfer; môđun tầm thường |
| membership test | phép kiểm tra tính thuộc |

A6 Chapter 13 (central simple algebras and the Brauer group) chose these words. The registry gives đại số quaternion, chuẩn của quaternion, đại số đơn tâm, đại số chia, định lý Skolem-Noether, tâm hóa tử của đại số con, định lý tâm hóa tử kép, tương đương Brauer, nhóm Brauer, định lý nhỏ Wedderburn and trường phân rã của đại số.

| English | Vietnamese |
|---|---|
| pure quaternion; conjugate | quaternion thuần ảo; liên hợp |
| central division algebra; "not central" | đại số chia tâm; không phải đại số tâm |
| homomorphism of algebras; inner automorphism | đồng cấu đại số; tự đẳng cấu trong |
| opposite algebra; algebraic closure | đại số đối; bao đóng đại số |
| split (algebra), splits | phân rã |
| maximal subfield; minimal polynomial | trường con tối đại; đa thức tối tiểu |
| crossed product; cyclic algebra | tích chéo; đại số cyclic |
| Galois cohomology; local field; global field | đối đồng điều Galois; trường địa phương; trường toàn cục |
| square (number); division with remainder | số chính phương; phép chia có dư |
| zero divisor; norm form; quadratic form | ước của không; dạng chuẩn; dạng toàn phương |
| Morita equivalence | tương đương Morita |
| dot product; cross product; positive orthonormal basis | tích vô hướng; tích có hướng; cơ sở trực chuẩn định hướng dương |
| transpose map; swap | ánh xạ chuyển vị; phép hoán đổi |

A6 Chapter 14 (Morita equivalence) chose these words. The registry gives tương đương Morita, môđun sinh của phạm trù môđun, môđun sinh xạ ảnh and đại số cơ bản (vành cơ bản).

| English | Vietnamese |
|---|---|
| passage ($M \mapsto M^n$) | phép chuyển |
| matrix unit | ma trận đơn vị cơ sở |
| quasi-inverse; inverse equivalence | giả nghịch đảo (as in F6); tương đương nghịch đảo |
| full idempotent ($e$ is full) | lũy đẳng đầy đủ ($e$ là đầy đủ) |
| reflects; keeps inclusions | phản ánh; bảo toàn quan hệ bao hàm |
| meet and join (lattice) | cận dưới đúng và cận trên đúng |
| directed family | họ có hướng |
| Morita class; Morita invariant | lớp Morita; bất biến Morita |
| closed under submodules, quotients and products | đóng với môđun con, thương và tích |
| projective generator (of an abelian category) | vật sinh xạ ảnh |
| triangular ring; block diagonal matrices | vành tam giác; ma trận chéo khối |
| path algebra; quiver; vertex, arrow; oriented cycle | đại số đường đi; quiver; đỉnh, mũi tên; chu trình có hướng |
| algebraic K-theory; global dimension | K-lý thuyết đại số; chiều toàn cục |
| sizes $n_1, \dots, n_r$ | các cỡ |
| scalar matrix; row vector | ma trận vô hướng; vectơ hàng |

### 5.8 Algebraic topology (G5)

The vi text of the G5 front and back matter chose these words. Where G4 uses a word, G5 uses the G4 word (see 5.4). The G5 chapters will make many of these words concepts, and the registry term is the word below.

| English | Vietnamese |
|---|---|
| fundamental group | nhóm cơ bản |
| covering space, covering map | không gian phủ, ánh xạ phủ |
| CW complex, cell complex, cell | phức CW, phức tế bào, ô |
| singular homology, cellular homology, reduced homology | đồng điều kỳ dị, đồng điều tế bào, đồng điều rút gọn |
| excision | phép cắt bỏ |
| boundary map, coboundary map | ánh xạ biên, ánh xạ đối biên |
| cochain, chain homotopy | đối xích, đồng luân xích |
| cup product, cap product | tích cup, tích cap |
| fundamental class, intersection form | lớp cơ bản, dạng giao |
| deformation retraction, contractible | phép co rút biến dạng, co rút được |
| suspension (of a space), cone | phép treo, nón |
| fibration | thớ hóa |
| finite space, beat point | không gian tôpô hữu hạn, điểm đập |
| universal coefficient theorem | định lý hệ số phổ dụng |
| invariance of domain | định lý bất biến miền |
| lens space, connected sum | không gian thấu kính, tổng liên thông |
| Lefschetz number, Hopf invariant | số Lefschetz, bất biến Hopf |
| oriented (manifold) | đã định hướng (as in G4) |

### 5.9 Functional analysis (N7)

The vi text of the N7 front and back matter chose these words, with the N6 and A2 words where they exist. The N7 chapters will make many of these words concepts, and then the registry term rules.

| English | Vietnamese |
|---|---|
| functional analysis | giải tích hàm |
| normed space, Banach space, Hilbert space | không gian định chuẩn, không gian Banach, không gian Hilbert |
| sup norm, operator norm, Euclidean norm | chuẩn sup, chuẩn toán tử, chuẩn Euclid |
| bounded operator, linear functional | toán tử bị chặn, phiếm hàm tuyến tính |
| dual space, double dual (bidual) | không gian đối ngẫu, không gian song đối ngẫu (as in A2) |
| separable | khả li |
| strictly convex, uniformly convex | lồi ngặt, lồi đều |
| weak topology, weak-star topology, weak-star compact | tôpô yếu, tôpô yếu-sao, compact yếu-sao |
| uniform boundedness principle | nguyên lý bị chặn đều |
| spectrum, spectral radius, resolvent | phổ, bán kính phổ, giải thức |
| adjoint (operator), adjoint (of a matrix) | toán tử liên hợp, ma trận liên hợp |
| Fredholm alternative | định lý luân phiên Fredholm |
| kernel (of an integral operator) | nhân |
| unit ball, unit sphere | hình cầu đơn vị, mặt cầu đơn vị |
| equicontinuous, nowhere dense, metrizable | đồng liên tục, không đâu trù mật, khả mêtric |
| Neumann series, Rayleigh quotient | chuỗi Neumann, thương Rayleigh |
| min-max principle, Weyl's law | nguyên lý min-max, luật Weyl |
| unitary (map, group) | unita |
| tempered distributions, Fréchet space, Sobolev space | các phân bố ôn hòa, không gian Fréchet, không gian Sobolev |
| Banach limit, ergodic theorem (mean, pointwise) | giới hạn Banach, định lý ergodic (trung bình, từng điểm) |
| currents (geometric measure theory) | các dòng |
| convex conjugate, subdifferential | liên hợp lồi, dưới vi phân |
| Brownian bridge, Karhunen-Loève expansion | cầu Brown, khai triển Karhunen-Loève |
| condensed, liquid (vector spaces) | cô đặc, lỏng |
| the closure of this book (its prerequisite books) | bao đóng các kiến thức cần có của cuốn sách này (as in T4) |
| Link sections | các mục “Liên kết” |

N7 Chapter 1 (normed and Banach spaces) chose these words. The registry gives không gian định chuẩn, không gian Banach, không gian các dãy dần về 0, chuẩn thương, không gian con có bù, không gian lồi ngặt, lồi đều, cơ sở Schauder, hệ Faber-Schauder, tính chất xấp xỉ, đẳng cấu không gian định chuẩn and khả li.

| English | Vietnamese |
|---|---|
| gap (between two functions), largest gap, root mean square gap | độ chênh, độ chênh lớn nhất, độ chênh căn trung bình bình phương |
| right shift, multiplication operator | phép dịch phải, toán tử nhân |
| running operators (of the book) | các toán tử được dùng xuyên suốt |
| metric completion, tail bound | bổ sung đầy đủ mêtric, cận phần đuôi |
| the choice in a class | cách chọn đại diện trong một lớp |
| compact ball theorem | định lý hình cầu compact |
| infimum, span | cận dưới đúng, bao tuyến tính |
| complement (linear algebra), range and kernel (of a projection) | phần bù, ảnh và hạt nhân |
| modulo (a subspace) | theo môđulô |
| max norm | chuẩn max |
| corners (of a unit ball), corners (of a piecewise linear function) | đỉnh, điểm gãy |
| flat piece, nearest point | mảnh phẳng, điểm gần nhất |
| parallelogram law, Clarkson's inequalities | đẳng thức hình bình hành (the registry term, from Chapter 2), bất đẳng thức Clarkson |
| extreme point | điểm cực biên |
| isometric isomorphism, isometry | đẳng cấu đẳng cự, phép đẳng cự |
| linear bijection, bounded both ways | song ánh tuyến tính, bị chặn theo cả hai chiều |
| hat function, hat coefficients, level (of hats) | hàm lều, hệ số lều, mức |
| broken line, dyadic points, nodes | đường gấp khúc, các điểm nhị phân, các nút |
| interpolant (Faber-Schauder) | hàm nội suy |
| step functions | các hàm bậc thang |
| golden section search | phép tìm kiếm lát cắt vàng |
| instance (Lean) | thể hiện |

N7 Chapter 2 (Hilbert spaces) chose these words. The registry gives đẳng thức hình bình hành, định lý Riesz-Fréchet, hệ trực chuẩn đầy đủ, đẳng thức Parseval, dạng song tuyến tính cưỡng bức, định lý Lax-Milgram and không gian Hilbert khả li (the registry had khả ly; this PR spells it khả li, as the 158 other uses and section 2.1 do). N7 Chapter 1 now also writes đẳng thức hình bình hành.

| English | Vietnamese |
|---|---|
| projection theorem, projection (of a vector), decomposition theorem | định lý hình chiếu (as in N6), hình chiếu, định lý phân tích |
| orthogonal sum, double complement | tổng trực giao, phần bù kép |
| polarization identity, conjugate linear | đẳng thức phân cực, tuyến tính liên hợp |
| point evaluation, point value | phép lấy giá trị tại điểm, giá trị tại điểm |
| representing vector | vectơ biểu diễn |
| hat (Galerkin basis function), tent ($G_a$) | hàm lều (as in N7 Chapter 1), hàm lều |
| corner (of $\lvert x \rvert$ at $0$) | điểm gãy (as in N7 Chapter 1) |
| Hilbert basis, Haar system, Haar function | cơ sở Hilbert, hệ Haar, hàm Haar |
| Gram matrix, Gram-Schmidt process, Bessel inequality | ma trận Gram, quá trình Gram-Schmidt, bất đẳng thức Bessel |
| badly conditioned, leading minors | có điều kiện xấu, định thức con chính góc (as in A2) |
| Céa's lemma, Galerkin solution, stiffness matrix, load vector | bổ đề Céa, nghiệm Galerkin, ma trận độ cứng, vectơ tải |
| weak solution, weak formulation, energy norm | nghiệm yếu, dạng yếu, chuẩn năng lượng |
| tridiagonal, mesh width $h$ | ba đường chéo, bước lưới $h$ |
| square-summable, square on its corner | bình phương khả tổng, hình vuông đứng trên một đỉnh |
| median (of a triangle), half axes (of an ellipse) | đường trung tuyến, các bán trục |
| up to conjugation | sai khác một phép liên hợp |
| even, odd extension | thác triển chẵn, thác triển lẻ |
| cut it down to $[-1, 1]$, cut it down so that it vanishes at $\pm \pi$ | thu hẹp về $[-1, 1]$, cắt lại để nó triệt tiêu tại $\pm \pi$ |
| dyadic number | số hữu tỉ nhị phân |

N7 Chapter 3 (bounded operators and dual spaces) chose these words. The registry gives toán tử tích phân, toán tử Volterra, toán tử dịch (dịch phải, dịch trái), toán tử nhân, toán tử khả nghịch, đối ngẫu của không gian định chuẩn, chuẩn của phiếm hàm and đẳng cấu đẳng cự.

| English | Vietnamese |
|---|---|
| kernel $k(x, y)$ of an integral operator, kernel $\ker T$ of a linear map | nhân, hạt nhân |
| integrate a function against a function of two variables | nhân một hàm với một hàm hai biến rồi lấy tích phân |
| range, closed range, bounded below | ảnh, ảnh đóng, bị chặn dưới |
| Neumann series, bounded inverse theorem | chuỗi Neumann, định lý nghịch đảo bị chặn |
| Schur test, Hilbert's inequality, Hilbert matrix | phép thử Schur, bất đẳng thức Hilbert, ma trận Hilbert |
| $n$ by $n$ section (of a matrix) | ma trận con góc cỡ $n$ nhân $n$ |
| gap (between $f$ and $e^x$), gap $\pi - \lVert H_n \rVert$ | độ chênh (as in N7 Chapter 1), hiệu |
| power method, singular value, tolerance | phương pháp lũy thừa, giá trị kỳ dị, dung sai |
| ridge (of a kernel), moving limits (of integration) | sống, cận biến thiên |
| ill posed, equations of the first, second kind | đặt không chỉnh, phương trình loại một, loại hai |
| point mass, ramp, mutually singular | khối lượng điểm, hàm dốc, kỳ dị lẫn nhau |
| tags, mesh (of a partition) | các điểm đánh dấu, đường kính phân hoạch |
| jump, slope (figure labels) | nhảy, hệ số góc |
| conjugate space (Banach's term), Banach limit | không gian liên hợp, giới hạn Banach |
| rank-nullity theorem | định lý hạng và số khuyết |

N7 Chapter 4 (the Hahn-Banach theorem) chose these words. The registry gives phiếm hàm dưới tuyến tính, định lý Hahn-Banach, song đối ngẫu của không gian định chuẩn, phép nhúng chính tắc vào song đối ngẫu, tập hút, tập cân, phiếm hàm Minkowski (form: cỡ), định lý tách Hahn-Banach and giới hạn Banach. This pull request changes the registry word for the bidual from “đối ngẫu thứ hai” to “song đối ngẫu”, the word of A2 and N7 Chapters 1 to 3.

| English | Vietnamese |
|---|---|
| gauge | cỡ |
| subadditive; positively homogeneous; dominated by | dưới cộng tính; thuần nhất dương; bị trội bởi |
| norm-preserving extension; one step of the extension | mở rộng bảo toàn chuẩn; một bước mở rộng |
| norming functional; enough functionals; separate points | phiếm hàm đạt chuẩn; đủ phiếm hàm; tách điểm |
| chain; totally ordered; comparable; transfinite induction | xích; được sắp thứ tự toàn phần; so sánh được; quy nạp siêu hạn |
| evaluation map | ánh xạ lấy giá trị (as in A2) |
| complemented (subspace); annihilator | bù được; linh hóa tử |
| unit ball, closed ball, open ball; unit sphere | hình cầu đơn vị, hình cầu đóng, hình cầu mở; mặt cầu đơn vị (as in N7 Chapters 1 to 3) |
| piece, rising piece, falling piece (of a piecewise linear function); slope | khúc, khúc đi lên, khúc đi xuống; độ dốc |
| half-space; half-plane; strip, band | nửa không gian; nửa mặt phẳng; dải |
| strict separation; separating line | tách ngặt; đường thẳng tách |
| ring (annulus); comb; polygon; box | vành khuyên; cái lược; đa giác; hình hộp |
| outer normal; counterclockwise | vectơ pháp tuyến hướng ra ngoài; ngược chiều kim đồng hồ |
| relative interior point; affine span | điểm trong tương đối; bao afin |
| strictly convex; uniformly convex | lồi ngặt; lồi đều |
| supremum; infimum | cận trên đúng; cận dưới đúng |
| finitely additive; natural density; window | cộng tính hữu hạn; mật độ tự nhiên; cửa sổ |
| weakly bounded; weakly closed | bị chặn yếu; đóng yếu |
| strong duality theorem; feasible point | định lý đối ngẫu mạnh; điểm chấp nhận được |
| convex conjugate; subdifferential; optimal control | liên hợp lồi; dưới vi phân; điều khiển tối ưu |
| well defined | xác định tốt |

N7 Chapter 5 (Baire category at work) chose these words. The registry gives định lý Banach-Steinhaus, định lý ánh xạ mở cho không gian Banach, định lý toán tử ngược bị chặn, toán tử đóng, định lý đồ thị đóng and định lý Hellinger-Toeplitz.

| English | Vietnamese |
|---|---|
| at work (chapter title) | trong thực hành |
| uniformly bounded; pointwise bounded; bounded below | bị chặn đều; bị chặn theo từng điểm; bị chặn dưới |
| converges strongly; converges in norm | hội tụ mạnh; hội tụ theo chuẩn |
| graph norm; closable; domain | chuẩn đồ thị; đóng được; miền xác định |
| secant; slope; difference quotient | cát tuyến; hệ số góc; tỉ sai phân |
| quadrature rule; nodes; weights | công thức cầu phương; nút; trọng số |
| trapezoid rule; Simpson's rule; Gauss rule; closed Newton-Cotes rule | công thức hình thang; công thức Simpson; công thức Gauss; công thức Newton-Cotes đóng |
| Dirichlet kernel; Fejér kernel; Lebesgue constant | nhân Dirichlet; nhân Fejér; hằng số Lebesgue |
| condensation of singularities | sự ngưng tụ các điểm kỳ dị |
| separately continuous bilinear map | ánh xạ song tuyến tính liên tục theo từng biến |
| successive approximation; local inverse; iterates | phép xấp xỉ liên tiếp; nghịch đảo địa phương; các phần tử lặp |
| position operator; null set; step function | toán tử vị trí; tập có độ đo không; hàm bậc thang |
| the numerical analysis volume C1 | cuốn C1 về giải tích số |

N7 Chapter 6 (duals of $L^p$ spaces and reflexivity) chose these words. The registry gives không gian Banach phản xạ (forms: không gian phản xạ, tính phản xạ), môđun lồi, định lý Milman-Pettis, độ đo có dấu, độ đo đếm, biến phân toàn phần and đối chiều. The registry name định lý toán tử ngược bị chặn (as in N7 Chapter 5) replaces “định lý nghịch đảo bị chặn” in this chapter.

| English | Vietnamese |
|---|---|
| norming function; norming functional | hàm chuẩn hóa; phiếm hàm đạt chuẩn (as in N7 Chapter 4) |
| in proportion; case of equality | tỉ lệ với nhau; trường hợp dấu bằng |
| pairing; bilinear pairing | giá trị ghép cặp; phép ghép cặp song tuyến tính (as in N7 Chapter 3) |
| set function; bounded additive set functions | hàm tập; các hàm tập cộng tính bị chặn |
| null sets; $\mu$-null sets | các tập có độ đo không; các tập có độ đo $\mu$ bằng không |
| isometric to; isometric copy; linear isometry | đẳng cự với; bản sao đẳng cự; phép đẳng cự tuyến tính |
| attains its norm; near-maximizer; nearest point | đạt chuẩn của nó; điểm gần đạt cực đại; điểm gần nhất |
| proper (closed) subspace; equivalent norm | không gian con (đóng) thực sự; chuẩn tương đương |
| James's space; James's theorem; Helly's lemma; Clarkson's theorem | không gian James; định lý James; bổ đề Helly; định lý Clarkson |
| Riemann's rearrangement theorem; Goldstine's theorem | định lý sắp xếp lại của Riemann; định lý Goldstine |
| difference quotient; integrand; iterated integral | tỉ sai phân (as in N7 Chapter 5); hàm dưới dấu tích phân; tích phân lặp |
| dyadic partition of level $n$; Lebesgue point | phân hoạch nhị phân cấp $n$; điểm Lebesgue |
| regular hexagon; side; corner; outer normal | lục giác đều; cạnh; đỉnh; pháp tuyến hướng ra ngoài |
| how round (a ball is); depth; disc | độ tròn; độ sâu; hình tròn |
| annihilator; quotient map; disjoint supports | linh hóa tử; ánh xạ thương; giá rời nhau |
| algebraic dual; maximal independent subfamily | đối ngẫu đại số; họ con độc lập tối đại |

N7 Chapter 7 (weak and weak-star topologies and the Banach-Alaoglu theorem) chose these words. The registry gives tôpô yếu của không gian định chuẩn (forms: tôpô yếu, mở yếu, đóng yếu), hội tụ yếu, tập compact yếu, bao lồi đóng, bổ đề Mazur, tôpô yếu-sao, tập cực, định lý Banach-Alaoglu, định lý Goldstine, định lý Eberlein-Šmulian, điểm cực biên của tập lồi and định lý Krein-Milman. This pull request changes the new registry words “tô pô yếu” and “tô pô yếu sao” to “tôpô yếu” and “tôpô yếu-sao”, the spelling of section 2 and N7 Chapters 1 to 6.

| English | Vietnamese |
|---|---|
| coarser, strictly coarser | thô hơn, thô hơn thực sự |
| weakly bounded; weak closure; tends weakly to | bị chặn yếu; bao đóng yếu; dần yếu tới |
| basic set, basic neighbourhood | tập cơ sở, lân cận cơ sở |
| initial topology; subbasis; subnet | tôpô đầu; tiền cơ sở; lưới con (registry) |
| weak lower semicontinuity | tính nửa liên tục dưới yếu |
| evaluations; pairing (map); pairings (numbers) | các phép lấy giá trị; phép ghép cặp; các giá trị ghép cặp |
| empirical measures; invariant probability measure | các độ đo thực nghiệm; độ đo xác suất bất biến |
| signed Radon measure; Radon probability measure; positive functional | độ đo Radon có dấu; độ đo xác suất Radon; phiếm hàm dương |
| “$\mu$ lives on (lies on) a set” | $\mu$ tập trung trên một tập |
| minimal face; chain (Zorn); order by inclusion | mặt tối tiểu; xích; sắp thứ tự theo quan hệ bao hàm |
| convex polygon; closed disc; half disc; half-space | đa giác lồi; hình tròn đóng; nửa hình tròn; nửa không gian |
| direct method of the calculus of variations; growth condition | phương pháp trực tiếp của phép tính biến phân; điều kiện tăng trưởng |
| grows at infinity; has a minimum | tăng ra vô cùng; có giá trị nhỏ nhất |
| Schur's theorem; Milman's converse; Banach and Saks theorem | định lý Schur; chiều đảo của Milman; định lý Banach và Saks |
| the sum telescopes; diagonal sequence | tổng thu gọn lại; dãy đường chéo |
| characters of a commutative Banach algebra; locally convex spaces | các đặc trưng của một đại số Banach giao hoán; các không gian lồi địa phương |

N7 Chapter 8 (adjoints and the spectrum of a bounded operator) chose these words. The registry gives toán tử liên hợp trong không gian Hilbert, toán tử liên hợp trong không gian Banach, phổ của toán tử, tập giải, giải thức của toán tử, phổ điểm, phổ liên tục, phổ dư, trị riêng xấp xỉ (forms: vectơ riêng xấp xỉ), miền giá trị số của toán tử, công thức bán kính phổ (form: công thức Gelfand) and định lý ánh xạ phổ. This pull request changes the new registry word “giá trị riêng xấp xỉ” to “trị riêng xấp xỉ”, the word of section 2 and N7 Chapters 1 to 7.

| English | Vietnamese |
|---|---|
| resolvent identity; Neumann series bound | đẳng thức giải thức; cận của chuỗi Neumann |
| adjoint of a linear map (A2); adjoint of a matrix | ánh xạ liên hợp; ma trận liên hợp |
| Riesz vector; inner product space | vectơ Riesz; không gian tích trong |
| unitarily equivalent; two-sided sequence; weights | tương đương unita; dãy hai phía; trọng số |
| block upper triangular; diagonal entry | tam giác trên theo khối; phần tử đường chéo |
| level curves; mean (of $h$ on a circle) | các đường mức; giá trị trung bình |
| Hardy space; Blaschke product; inner function; radial limits | không gian Hardy; tích Blaschke; hàm trong; giới hạn theo bán kính |
| zeros (of a function); boundary point; unit circle; open unit disc | không điểm; điểm biên; đường tròn đơn vị; đĩa đơn vị mở |
| extends to (holomorphic); invariant under $S$ | thác triển thành; bất biến đối với $S$ |
| left inverse; right inverse; identity map | nghịch đảo trái; nghịch đảo phải; ánh xạ đồng nhất |
| complex Banach algebra with a unit; normed ring; C*-algebra | đại số Banach phức có đơn vị; vành định chuẩn; C*-đại số |
| spectral theorem; Wiener's lemma; Gelfand's formula | định lý phổ; bổ đề Wiener; công thức Gelfand |
| “the shift $c I$” (adding $c I$) | việc cộng thêm $c I$ (to keep phép dịch for $S$) |
| locate (the spectrum) | định vị, khoanh vùng |
| up to rounding; discretize | sai khác một sai số làm tròn; rời rạc hóa |
| minor axis; filled ellipse; flat (ellipse) | trục nhỏ; hình elip đặc; suy biến |

N7 Chapter 9 (compact operators and the Fredholm alternative) chose these words. The registry gives toán tử compact, toán tử hạng hữu hạn, định lý Schauder về toán tử liên hợp, lý thuyết Riesz-Schauder, định lý luân phiên Fredholm, toán tử Fredholm, chỉ số của toán tử Fredholm and định lý điểm bất động Schauder. As in N7 Chapters 3 to 8, range is ảnh and kernel (of an operator) is hạt nhân, while the kernel of an integral operator is nhân.

| English | Vietnamese |
|---|---|
| cokernel; codimension; annihilator | đối hạt nhân; đối chiều; linh hóa tử |
| degenerate kernel; symmetric kernel; transposed equation | nhân suy biến; nhân đối xứng; phương trình chuyển vị |
| exceptional value (of $\lambda$) | giá trị ngoại lệ |
| quadrature rule; trapezoid rule; Gauss rule; nodes; weights | công thức cầu phương; công thức hình thang; công thức Gauss; nút; trọng số |
| chain (of kernels, of ranges); stops | xích; dừng |
| almost orthogonal elements (Riesz lemma) | các phần tử gần trực giao |
| invariant subspace problem | bài toán không gian con bất biến |
| completely continuous | hoàn toàn liên tục |
| rank-nullity theorem; inclusion map | định lý hạng và số khuyết; phép bao hàm |
| $\varepsilon$-net; standard simplex; convex hull | $\varepsilon$-lưới; đơn hình chuẩn; bao lồi |
| perturbation (small, compact) | nhiễu (nhỏ, compact) |
| locally constant (index) | hằng địa phương |
| telescopes (a sum) | rút gọn liên tiếp |
| principal minor | định thức con chính |

N7 Chapter 10 (the spectral theorem for compact self-adjoint operators) chose these words. The registry gives định lý phổ cho toán tử tự liên hợp compact, nguyên lý min-max cho toán tử compact, toán tử Hilbert-Schmidt, hạch Mercer, định lý Mercer, toán tử lớp vết and định lý Hilbert-Schmidt. As in Chapter 9, the kernel of an integral operator is nhân, so a positive kernel is nhân dương, and only the registry term Mercer kernel is hạch Mercer.

| English | Vietnamese |
|---|---|
| vibrating string; mode; membrane | sợi dây dao động; mode (dao động); màng rung |
| test function; test vector; Gram matrix; sweep (Jacobi) | hàm thử; vectơ thử; ma trận Gram; lượt quét |
| Schmidt expansion; Schmidt pair | khai triển Schmidt; cặp Schmidt |
| Hilbert-Schmidt norm; Hilbert-Schmidt class | chuẩn Hilbert-Schmidt; lớp Hilbert-Schmidt |
| square integrable (kernel); of positive type | bình phương khả tích; kiểu dương |
| Weyl's law; counting function | luật Weyl; hàm đếm |
| Green operator; energy form; regular (problem); weight | toán tử Green; dạng năng lượng; chính quy; trọng |
| second difference matrix; bump function | ma trận sai phân cấp hai; hàm dạng bướu |

N7 Chapter 11 (Banach algebras and Gelfand theory) chose these words. The registry gives đại số Wiener, bổ đề Wiener, đại số Banach, định lý Gelfand-Mazur, đặc trưng, không gian đặc trưng, không gian các iđêan tối đại, biến đổi Gelfand, đại số Banach có phép đối hợp, C*-đại số, định lý Gelfand-Naimark giao hoán and phép tính hàm liên tục. An ideal is iđêan, as in A7, and the N registry entry for the maximal ideal space now spells it that way too.

| English | Vietnamese |
|---|---|
| unit (of an algebra); invertible; inverse | phần tử đơn vị; khả nghịch; nghịch đảo |
| norming functional; division algebra; disc algebra | phiếm hàm đạt chuẩn; đại số chia; đại số đĩa |
| radical; zero divisor; matrix units; state | căn; ước của không; các ma trận sơ cấp; trạng thái |
| normed ring; closed bidisc; evaluation | vành định chuẩn; song đĩa đóng; phép lấy giá trị |
| essential supremum; translate; completion | cận trên cốt yếu; tịnh tiến; bổ sung đầy đủ |
| Tauberian theorem; Pontryagin duality; critical line | định lý Tauber; đối ngẫu Pontryagin; đường tới hạn |
| indicator function; polar decomposition; positive square root | hàm chỉ thị; phân tích cực; căn bậc hai dương |

N7 Chapter 12 (locally convex spaces and distributions) chose these words. The registry gives nửa chuẩn, không gian vectơ tôpô, không gian lồi địa phương, không gian Fréchet, hàm trơn có giá compact, không gian các hàm thử, phân bố Schwartz, phân bố delta Dirac, giá trị chính của 1/x, cấp của phân bố, giá của phân bố, đạo hàm của phân bố, sự hội tụ của các phân bố and nghiệm cơ bản của toán tử vi phân. A distribution is always "phân bố", never "phân phối", as in N8.

| English | Vietnamese |
| --- | --- |
| separating family (of seminorms); basic set | họ (nửa chuẩn) tách điểm; tập cơ sở |
| gauge; absorbing; balanced | phiếm hàm Minkowski (as in N7 Chapter 4); tập hút; cân |
| corner (of $\lvert x \rvert$ at $0$); jump; step function | điểm gãy (as in N7 Chapter 1); bước nhảy; hàm bậc thang |
| bump, bump function; cutoff | bướu, hàm bướu; hàm cắt |
| mollifier; mollified function; mollify | hàm làm trơn (as in N6); hàm được làm trơn, bản làm trơn; làm trơn |
| test function; support; locally integrable | hàm thử; giá; khả tích địa phương |
| pairing (the value; the operation) | giá trị ghép cặp; phép ghép cặp (as in N7 Chapter 6) |
| point mass; density | khối lượng điểm; mật độ |
| derivative as a distribution; pointwise derivative | đạo hàm theo nghĩa phân bố; đạo hàm theo từng điểm |
| Heaviside function; Dirac comb | hàm Heaviside; lược Dirac |
| annulus; shell; outward normal | hình vành khăn; vỏ cầu; pháp tuyến hướng ra ngoài |
| exhaustion (of an open set); compact convergence | dãy vét cạn (as in N5 Chapter 10); hội tụ compact |
| Montel space; barrelled space | không gian Montel; không gian thùng |
| rapidly decreasing; tempered distribution | giảm nhanh; phân bố ôn hòa (as in N8) |

### 5.10 Probabilistic method (D4)

The vi text of the D4 front and back matter chose these words, with the P1, P3, D3 and F2 words where they exist. The D4 chapters will make many of these words concepts, and then the registry term rules.

| English | Vietnamese |
|---|---|
| player (tournament); score sequence; kings | đấu thủ; dãy điểm; các vua |
| fair coin; fair bits; heads | đồng xu cân đối; bit cân đối; mặt ngửa |
| explicit construction; deterministic algorithm | cách dựng tường minh; thuật toán tất định |
| increasing property; increasing family; increasing event | tính chất tăng; họ tăng; biến cố tăng |
| expectation threshold; critical probability | ngưỡng kỳ vọng; xác suất tới hạn |
| logarithmic factor | thừa số lôgarit |
| deletion method; first moment principle | phương pháp xóa; nguyên lý mômen bậc nhất |
| coupling; pairwise independence | phép ghép cặp; tính độc lập từng đôi |
| lemmas of Borel and Cantelli; Azuma and Hoeffding | các bổ đề Borel-Cantelli; bất đẳng thức Azuma-Hoeffding |
| property B; sum-free set; dominating set | tính chất B; tập không chứa tổng; tập thống trị |
| crossing lemma; giant component; connectivity | bổ đề giao cắt; thành phần khổng lồ; tính liên thông |
| four functions theorem; product measure | định lý bốn hàm; độ đo tích |
| hereditary discrepancy; choice number; independence number; clique number | độ lệch di truyền; số chọn; số độc lập; số clique |
| longest increasing subsequence; distinct subset sums | dãy con tăng dài nhất; các tổng tập con đôi một khác nhau |
| seed; small sample spaces | hạt giống; không gian mẫu nhỏ |
| sunflowers; spanning trees of bounded degree | các hoa hướng dương; cây khung có bậc bị chặn |
| whp (with high probability) | whp (giữ nguyên chữ viết tắt) |
| regularity lemma; removal lemma; cap set problem | bổ đề chính quy; bổ đề xóa bỏ; bài toán tập mũ |
| flag algebras; graph limits; hypergraph container theorem | các đại số cờ; giới hạn đồ thị; định lý container cho siêu đồ thị |
| Fourier expansion; influence; junta theorem | khai triển Fourier; ảnh hưởng; định lý junta |
| hypercontractivity; invariance principle; majority is stablest | tính siêu co; nguyên lý bất biến; hàm đa số là ổn định nhất |
| gap amplification; balls into bins; hashing | phép khuếch đại khoảng cách; bỏ bi vào hộp; băm |
| polynomial identity testing; streaming | kiểm tra đồng nhất thức đa thức; xử lý luồng dữ liệu |
| rotations of Pósa; spanning structures; cavity method; stochastic block model | các phép quay của Pósa; các cấu trúc khung; phương pháp hốc; mô hình khối ngẫu nhiên |
| sub-Gaussian; convex distance inequality; matrix concentration | dưới Gauss; bất đẳng thức khoảng cách lồi; sự tập trung của ma trận |
| chaining; majorizing measure theorem | phương pháp xâu chuỗi; định lý độ đo trội |
| distributive lattice; partial coloring lemma; list edge coloring | dàn phân phối; bổ đề tô màu một phần; tô màu cạnh theo danh sách |
| Boolean Functions (D9); Information Theory (P5) | Hàm Boole; Lý thuyết thông tin |
| lower tail; uniform variable; girth | đuôi dưới; biến đều; chu vi vòng |
| complete 3-partite graph; Landau's condition; Landau's king theorem | đồ thị 3-phần đầy đủ; điều kiện Landau; định lý Landau về vua |

D4 Chapter 1 (the first moment method) chose these words. The registry gives giải đấu k-nghịch lý, phương pháp mômen bậc nhất, siêu đồ thị, siêu đồ thị đều, tính chất B, giải đấu, đơn sắc, biến chỉ thị, tính tuyến tính của kỳ vọng, số Ramsey, mặt phẳng Fano, tô màu theo danh sách, số chọn and tập không chứa tổng. The front and back matter now say mômen and tập thống trị, as the registry does.

| English | Vietnamese |
|---|---|
| count (noun); mean; outcome | số đếm; trung bình, kỳ vọng; kết cục |
| union bound; averaging argument | cận hợp; lập luận lấy trung bình |
| round robin; common winner; failing set | thi đấu vòng tròn; người thắng chung; tập thất bại |
| transitive (sub)tournament; cyclic triangle | giải đấu (con) bắc cầu; tam giác vòng |
| quadratic residue tournament; residue | giải đấu thặng dư bậc hai; thặng dư |
| Paley coloring; random multiplier | cách tô Paley; số nhân ngẫu nhiên |
| split (of the colors); bad vertex | cách chia; đỉnh xấu |
| k-choosable; choosability | $k$-chọn được; tính chọn được |
| up to a factor; sharpens; sharp | sai khác một thừa số; làm chặt; chặt |
| bit mask; seed; generator | mặt nạ bit; hạt giống; bộ sinh |
| local lemma; second moment | bổ đề địa phương; mômen bậc hai |
| this volume | cuốn sách này |

D4 Chapter 2 (alterations and deletion) chose these words. The registry gives phương pháp xóa (phương pháp sửa đổi), tập thống trị (số thống trị), số giao cắt, chu vi vòng, khoảng cách Hamming and đồ thị phẳng.

| English | Vietnamese |
|---|---|
| alteration; deletion; repair step | sửa đổi; phép xóa; bước sửa |
| drawing (of a graph); good drawing; crossing | hình vẽ (as in D3); hình vẽ tốt; giao điểm |
| crossing lemma; plane graph; simple curve | bổ đề giao cắt; đồ thị phẳng đã vẽ; đường cong đơn |
| incidence; incidence graph | liên thuộc; đồ thị liên thuộc |
| undominated; greedy bound; deletion bound | chưa bị thống trị; cận tham lam; cận từ phép xóa |
| binary code; codeword; Hamming ball; rate | mã nhị phân; từ mã; quả cầu Hamming; tốc độ |
| induced subgraph; complement | đồ thị con cảm sinh; đồ thị bù |
| triangle-free process; the nibble | quá trình không chứa tam giác; kỹ thuật nibble |
| multigraph; multiplicity; bisector line | đa đồ thị; bội; đường trung trực |
| falling power | giai thừa giảm |

D4 Chapter 3 (the second moment method) chose these words. The registry gives phương pháp mômen bậc hai (the registry had mô-men; it now says mômen, as every other entry does), với xác suất cao, bất đẳng thức Paley-Zygmund, tập có tổng tập con phân biệt and tập trung tại hai điểm.

| English | Vietnamese |
|---|---|
| least largest element; Conway and Guy sets | phần tử lớn nhất tối thiểu; các tập của Conway và Guy |
| spread; samples; true value | độ phân tán; mẫu; giá trị thực |
| 4-set (of vertices); k-set; spans a copy | tập 4 đỉnh; tập $k$ phần tử; sinh ra một bản sao |
| clique of size k; color class; branch and bound | clique có $k$ đỉnh; lớp màu; nhánh và cận |
| densest part; dense part; pendant edge | phần dày nhất; phần dày; cạnh treo |
| small subgraphs; automorphism; overlap | đồ thị con nhỏ; tự đẳng cấu; phần giao |
| binomial law; normal law; Poisson law | phân phối nhị thức; phân phối chuẩn; phân phối Poisson |
| central limit theorem; method of moments; Janson inequalities | định lý giới hạn trung tâm; phương pháp mômen; các bất đẳng thức Janson |
| almost all; exponentially small; in probability | hầu hết; nhỏ theo hàm mũ; theo xác suất |
| counted with multiplicity; normal order | tính cả bội; bậc chuẩn |
| run of heads; tails; toss | chuỗi mặt ngửa liên tiếp; mặt sấp; lần tung |
| identity; transposition; cycle of length 2 | phép đồng nhất; phép chuyển vị; chu trình độ dài 2 |

D4 Chapter 4 (random graphs G(n, p)) chose these words. The registry gives đồ thị ngẫu nhiên nhị thức, đồ thị ngẫu nhiên đều, tính chất đồ thị đơn điệu, hàm ngưỡng, ngưỡng sắc, đồ thị cân bằng, đồ thị cân bằng ngặt, thành phần khổng lồ, đồ thị Rado, quá trình phân nhánh, xác suất tuyệt chủng and ghép cặp (phép ghép cặp in prose).

| English | Vietnamese |
|---|---|
| coarse threshold; critical window; hitting time | ngưỡng thô; cửa sổ tới hạn; thời điểm chạm |
| random graph process; expectation threshold; double jump | quá trình đồ thị ngẫu nhiên; ngưỡng kỳ vọng; bước nhảy kép |
| factorial moments; tends in law to; limit law | mômen giai thừa; hội tụ theo phân phối tới; phân phối giới hạn |
| isolated vertex; isolated edge; proper subgraph | đỉnh cô lập; cạnh cô lập; đồ thị con thực sự |
| maximum density; pendant path; overlapping copies | mật độ cực đại; đường đi treo; các bản sao chồng lên nhau |
| exploration process; active / neutral vertices; reveal (a pair) | quá trình khám phá; đỉnh hoạt động / trung tính; làm lộ |
| random walk; drift; excursion | bước ngẫu nhiên; độ trôi; chuyến đi |
| subcritical phase; sprinkling; fixed point iteration | pha dưới tới hạn; kỹ thuật rắc cạnh; phép lặp điểm bất động |
| theta graph; figure eight; dumbbell | đồ thị theta; hình số tám; quả tạ |
| geometric skips; non-edges; closed under isomorphism | các bước nhảy hình học; các cặp không phải là cạnh; đóng với phép đẳng cấu |
| witness; back and forth method; local obstacle | nhân chứng; phương pháp tiến lùi; vật cản địa phương |
| union-find | union-find (kept in English) |

D4 Chapter 5 (the Lovász local lemma) chose these words. The registry gives đồ thị phụ thuộc của các biến cố, bổ đề địa phương Lovász, thuật toán Moser-Tardos (thuật toán lấy mẫu lại), độc lập toàn phần, mệnh đề tuyển (mệnh đề in prose), literal, dạng chuẩn hội, phép gán chân trị, thỏa được, chỉ số sắc số danh sách and bậc ra. The figure sidecar of d4-lll-ramsey now says mômen, as the registry does.

| English | Vietnamese |
|---|---|
| bad event; good point; weight (of an event) | biến cố xấu; điểm tốt; trọng số |
| symmetric local lemma; lopsided local lemma; Shearer's bound | bổ đề địa phương đối xứng; bổ đề địa phương lệch; cận của Shearer |
| negative dependence; near (events); neighbor (in a dependency graph) | phụ thuộc âm; gần nhau; đỉnh kề |
| resampling; log (of a run); witness tree; proper tree | lấy mẫu lại; nhật ký; cây chứng kiến; cây hợp lệ |
| setting (of the algorithm); run (of the algorithm) | khung cảnh; lần chạy |
| ring of blocks; violated clause; assignment | vòng các khối; mệnh đề tuyển bị vi phạm; phép gán |
| list assignment; L-coloring; clash | phép gán danh sách; $L$-tô màu; xung đột |
| out-neighbor; in-neighbor; even cycle | đỉnh ra kề; đỉnh vào kề; chu trình chẵn |
| arithmetic progression; van der Waerden number | cấp số cộng; số van der Waerden |
| Latin transversal; semi-random method; backtracking search | tập ngang Latinh; phương pháp nửa ngẫu nhiên; tìm kiếm quay lui |

D4 Chapter 6 (dependent random choice) chose these words. The registry gives lựa chọn ngẫu nhiên phụ thuộc, lân cận, số Ramsey của đồ thị, đồ thị siêu lập phương and phép chia nhỏ. The 1-subdivision is phép chia nhỏ bậc 1, in plain text as in the figure sidecar.

| English | Vietnamese |
|---|---|
| common neighborhood; common neighbors; part (of a bipartite graph) | lân cận chung; đỉnh kề chung; phần |
| bad set; good set; rich set; pool; with repetition | tập xấu; tập tốt; tập giàu; tập nguồn; có lặp lại |
| embedding; injective map; greedy | phép nhúng; đơn ánh; tham lam |
| monochromatic; 2-coloring; solid / dashed (edges) | đơn sắc; cách tô 2 màu; nét liền / nét đứt |
| cube $Q_d$; binary words; weight | hình lập phương; từ nhị phân; trọng số |
| branch vertices; extremal number; norm graphs | đỉnh nhánh; số cực trị; đồ thị chuẩn |
| degenerate, $r$-degenerate; degeneracy | suy biến, $r$-suy biến; độ suy biến |
| sum sets; additive combinatorics; density theorems | tập tổng; tổ hợp cộng tính; các định lý mật độ |

D4 Chapter 7 (exposure martingales and the bounded differences inequality) chose these words. The registry gives martingale phơi bày (martingale phơi bày cạnh, martingale phơi bày đỉnh), hàm Lipschitz theo cạnh (hàm Lipschitz theo đỉnh), khoảng cách lồi, bất đẳng thức Talagrand and hàm có chứng nhận. The weight of a point of the cube is trọng số, as in Chapter 6, and whp stays as in the earlier chapters.

| English | Vietnamese |
|---|---|
| bounded differences inequality; window; spread | bất đẳng thức hiệu bị chặn; cửa sổ; độ phân tán |
| expose (a pair); pair indicator; filtration | làm lộ (một cặp); biến chỉ báo của cặp; bộ lọc |
| clique number; independence number; spans a 3-colorable graph | số clique; số độc lập; cảm sinh một đồ thị tô được bằng 3 màu |
| balls and bins; empty bin; isoperimetric inequality | bóng và hộp; hộp rỗng; bất đẳng thức đẳng chu |
| certificate; median, integer median | chứng chỉ; trung vị, trung vị nguyên |
| longest increasing subsequence; patience sorting; pile | dãy con tăng dài nhất; sắp xếp patience; chồng |
| edge disjoint cliques; mean effect; logarithmic Sobolev inequality | các clique rời nhau theo cạnh; ảnh hưởng trung bình; bất đẳng thức Sobolev lôgarit |

D4 Chapter 8 (correlation inequalities) chose these words. The registry gives tập trên (họ tăng, biến cố tăng), tập dưới (họ giảm, biến cố giảm), bất đẳng thức Harris (bất đẳng thức Harris-Kleitman), hàm log-siêu môđula (độ đo log-siêu môđula), định lý bốn hàm (bất đẳng thức Ahlswede-Daykin) and bất đẳng thức FKG. The figure sidecars already say tập trên, tập dưới and trọng số.

| English | Vietnamese |
|---|---|
| positively correlated; negatively correlated; gap | tương quan dương; tương quan âm; khoảng chênh |
| joins; meets (of two families); supermodular | họ các hợp; họ các giao; siêu môđula |
| intersecting family; maximal intersecting family | họ giao nhau; họ giao nhau tối đại |
| disjoint occurrence; certify; inequality of van den Berg and Kesten | sự xảy ra rời nhau; chứng nhận; bất đẳng thức van den Berg-Kesten |
| uniform spanning tree; chord; kite | cây khung ngẫu nhiên đều; dây cung; cánh diều |
| Ising model; positive coupling; distributive lattice; join-irreducible | mô hình Ising; tương tác dương; dàn phân phối; bất khả quy đối với hợp |
| bit mask; edge-disjoint crossings; largest flow; augmenting path | mặt nạ bit; các đường băng qua không chung cạnh; luồng cực đại; đường tăng |

D4 Chapter 9 (Janson's inequality) chose these words. The registry gives bất đẳng thức Janson and nguyên lý Poisson.

| English | Vietnamese |
|---|---|
| Janson's setting; extended form | khung cảnh Janson; dạng mở rộng |
| Brun's sieve; alternating partial sums | sàng Brun; các tổng riêng đan dấu |
| dependent pairs; ordered pairs | các cặp phụ thuộc; các cặp có thứ tự |
| lower tail; upper tail; infamous upper tail | đuôi dưới; đuôi trên; “đuôi trên khét tiếng” |
| proper coloring; greedy coloring; color class | cách tô màu đúng; cách tô tham lam; lớp màu |
| standard error; geometric (skip) | sai số chuẩn; có phân phối hình học |
| Stein and Chen method | phương pháp Stein-Chen |
| 3-term arithmetic progression | cấp số cộng $3$ số hạng |

D4 Chapter 10 (discrepancy) chose these words. The registry gives độ lệch, ma trận Hadamard, tô màu một phần (phép tô màu một phần in prose) and độ lệch di truyền (độ lệch tuyến tính for the linear discrepancy). A standard deviation is độ lệch chuẩn, always with chuẩn, so it does not clash with độ lệch.

| English | Vietnamese |
|---|---|
| set system; restriction; degree (of a point) | hệ tập; hạn chế; bậc |
| coloring (by signs); set sum | phép tô màu (bằng dấu); tổng trên tập |
| box; round; shaded cell | hộp; vòng; ô được tô đậm |
| floating coloring; floating, fixed point; active set | phép tô màu thả nổi; điểm nổi, điểm cố định; tập hoạt động |
| edge walk; frozen; tight | bước đi trên cạnh; đóng băng; chặt |
| semidefinite program | bài toán quy hoạch nửa xác định |
| arithmetic progression; step | cấp số cộng; công sai |
| seed; incidence | hạt giống; quan hệ liên thuộc |

D4 Chapter 11 (derandomization) chose these words. The registry gives phương pháp kỳ vọng có điều kiện, bài toán lát cắt cực đại (lát cắt cực đại in prose; a largest cut is lát cắt lớn nhất and a large cut lát cắt lớn, as in D1 and P3), trò chơi Maker-Breaker, hàm ước lượng bi quan, độc lập k-bộ and không gian mẫu nhỏ.

| English | Vietnamese |
|---|---|
| side (of a cut); placed neighbor; tie | phía; láng giềng đã đặt; hòa |
| clause; literal; assignment; satisfy | mệnh đề tuyển; literal; phép gán; thỏa |
| tree of partial assignments; prefix; possible (prefix) | cây các phép gán bộ phận; tiền tố; khả dĩ |
| Maker, Breaker (players); move; claim; round | Maker, Breaker; nước đi; chiếm; vòng |
| winning set; alive, dead (set); free point; position | tập thắng; sống, chết; điểm tự do; vị trí |
| potential (of a position) | hàm thế |
| estimator; exponential moment; union bound | hàm ước lượng; mômen mũ; cận hợp |
| set balancing; randomized rounding; fractional solution | cân bằng hệ tập; làm tròn ngẫu nhiên; nghiệm phân số |
| parity; Horner's rule; Bertrand's postulate | tính chẵn lẻ; quy tắc Horner; định đề Bertrand |
| maximal independent set | tập độc lập tối đại |
| biased game; k in a row | trò chơi lệch; trò chơi k ô liên tiếp |

D4 Chapter 12 (thresholds and the Kahn-Kalai conjecture) chose these words. The registry gives xác suất tới hạn, ngưỡng kỳ vọng, ngưỡng kỳ vọng phân số, độ đo trải, định lý Park-Pham and hoa hướng dương. An up-set is họ tăng here, glossed once as tập trên to tie it to Chapter 8. Logarithm is lôgarit, as in the rest of D4 vi. A preprint is bản tiền ấn phẩm, and refereed is bình duyệt.

| English | Vietnamese |
|---|---|
| cover; cost; weak cover | phủ; chi phí; phủ yếu |
| nontrivial up-set; ground set; transversal | họ tăng không tầm thường; tập nền; tập ngang |
| minimal fragment; counting lemma; halving | mảnh tối tiểu; bổ đề đếm; phép chia đôi |
| linear forest; unit (contracted path); cyclic order | rừng tuyến tính; khối; thứ tự vòng |
| copy; star; spanning path | bản sao; hình sao; đường đi khung |
| sunflower conjecture; spread lemma; well spread | giả thuyết hoa hướng dương; bổ đề trải; trải tốt |
| linear programming duality; feasible | đối ngẫu quy hoạch tuyến tính; chấp nhận được |
| infimum; supremum | cận dưới đúng; cận trên đúng |
| weight function; local property; influence | hàm trọng số; tính chất địa phương; độ ảnh hưởng |
| phase transition; forbidden pattern; falling factorial | chuyển pha; mẫu bị cấm; giai thừa giảm |
| Shamir's problem; lower set; stated (block title) | bài toán Shamir; tập dưới; phát biểu không chứng minh |

### 5.11 Type theory (F7)

F7 Chapter 11 (identity types) chose these words. The registry gives kiểu đồng nhất, quy nạp đường, tiên đề K, mô hình grupoit, kiểu co rút được, tiên đề đơn trị, lý thuyết kiểu đồng luân, hàm khử and dạng chuẩn tắc. The kernel is nhân kiểm tra (registry proof-kernel); Chapters 1 to 10 still say hạt nhân in places, and the univalence axiom is tiên đề đơn trị.

| English | Vietnamese |
|---|---|
| eliminator; recursor; motive | hàm khử; hàm đệ quy nguyên thủy; động cơ |
| normal form; weak head normal form | dạng chuẩn tắc; dạng chuẩn tắc đầu yếu |
| based path induction; transport | quy nạp đường có gốc; vận chuyển |
| groupoid; endpoint; base point; loop | grupoit; đầu mút; điểm gốc; vòng |
| fiber; center (of contraction) | thớ; tâm (co rút) |
| heterogeneous equality; stuck (term) | đẳng thức không thuần nhất; bị kẹt |
| trace; intensional; extensional | vết; nội hàm; ngoại diên |
| canonicity; h-level; mere proposition | tính chính tắc; mức h; mệnh đề thuần |
| higher inductive type; cubical type theory | kiểu quy nạp bậc cao; lý thuyết kiểu lập phương |
| univalent foundations; Rezk completion | nền tảng đơn trị; đầy đủ hóa Rezk |
| formation, introduction, elimination, computation rule | quy tắc hình thành, đưa vào, khử, tính toán |
| sort (Sort); the kernel checks | loại; nhân kiểm tra xét |
| Link (section title) | Liên kết (as the other volumes; Chapters 5, 10 and 11 said Liên hệ) |
| the kernel (Chapters 1 to 10) | nhân kiểm tra (they said hạt nhân) |

F7 Chapter 12 (the Lean kernel) chose these words. The front and back matter now say nhân kiểm tra for the kernel. Tactic stays chiến thuật and elaborator stays bộ tinh chế, as in Chapters 1 to 10.

| English | Vietnamese |
|---|---|
| parser; tactic; type class; coercion; notation | bộ phân tích cú pháp; chiến thuật; lớp kiểu; phép ép kiểu; ký pháp |
| elaborator; metaprogram; tag; unification | bộ tinh chế; siêu chương trình; thẻ; phép hợp nhất |
| literal; raw literal; binder; locally nameless | literal; literal thô; toán tử ràng buộc; locally nameless |
| local context; level parameter; instantiated | ngữ cảnh cục bộ; tham số cấp; được cụ thể hóa |
| reducibility hint; regular (hint); height | gợi ý rút gọn; thông thường; độ cao |
| opaque constant; unfold; quick test; heuristic | hằng mờ; mở; phép kiểm tra nhanh; quy tắc kinh nghiệm |
| mutual inductive block; nested inductive type; nested occurrence | khối quy nạp tương hỗ; kiểu quy nạp lồng; lần xuất hiện lồng |
| large elimination; minor premise | phép khử lớn; tiền đề phụ |
| well-founded recursion; measure; fuel | đệ quy có cơ sở; số đo; nhiên liệu |
| export (noun); export file; export format | bản xuất; tệp xuất; định dạng xuất |
| strongly connected components; chain of uses | thành phần liên thông mạnh; chuỗi các lần dùng |
| Boolean topos; choice function; axiom of extensionality | topos Boole; hàm chọn; tiên đề ngoại diên |
| toolchain; header; replay; spine; fragment | bộ công cụ; phần đầu tệp; chạy lại; xương sống; mảnh |
| compiler; cache; metadata; ill-typed | trình biên dịch; bộ nhớ đệm; siêu dữ liệu; định kiểu sai |
| verified kernel; reference manual | nhân kiểm tra đã được kiểm chứng; tài liệu tham khảo |

F7 Chapter 13 (consistency and strength) chose these words. The registry gives phi mâu thuẫn tương đối, độ mạnh phi mâu thuẫn, tính chính tắc and mô hình tập hợp. The ZF axioms keep their F3 names (tiên đề ngoại diên, tiên đề cặp, tiên đề tách, tiên đề tập lũy thừa), and well-founded trees stay cây bị chặn dưới tốt as in Chapter 8.

| English | Vietnamese |
|---|---|
| equiconsistent; consistent relative to S | phi mâu thuẫn ngang nhau; phi mâu thuẫn so với S |
| falsity; closed proof; sentence (of arithmetic) | mệnh đề sai; chứng minh đóng; câu |
| shape lemma; existence property; disjunction property | bổ đề hình dạng; tính chất tồn tại; tính chất tuyển |
| witness; major premise; reduct; common reduct | nhân chứng; tiền đề chính; kết quả rút gọn; hạng thức rút gọn chung |
| subject reduction; provably total | tính bảo toàn kiểu qua rút gọn; chứng minh được là toàn phần |
| decidable set of axioms; derivability conditions | tập tiên đề quyết định được; các điều kiện suy dẫn được |
| ladder; rung; interleave | chiếc thang; bậc; đan xen |
| Grothendieck universe; strong limit cardinal | vũ trụ Grothendieck; bản số giới hạn mạnh |
| constructive set theory; bar induction; Δ^1_2 comprehension | lý thuyết tập hợp kiến thiết; quy nạp thanh; tiên đề hiểu Δ^1_2 |
| forcing; independence results; foundations | phương pháp cưỡng bức; các kết quả độc lập; nền tảng |
| type-theoretic description / choice (TTDA, TTCA) | tiên đề mô tả; tiên đề chọn |
| membership; bounded quantifier; successor of a set | quan hệ thuộc; lượng từ bị chặn; tập kế tiếp |

### 5.12 Commutative algebra (A7) and Riemann surfaces (G6)

A7 Chapter 2 (localization) and the G6 front and back matter chose these words. Nullstellensatz stays in German, and a bare "Jacobian" in G6 means the variety, so it is đa tạp Jacobi.

| English | Vietnamese |
|---|---|
| split; inert; ramified | phân rã; trơ; phân nhánh |
| Stellenring | “vành của một vị trí” |
| fibre ring; canonical map | vành thớ; ánh xạ chính tắc |
| locally free; presentation matrix | tự do địa phương; ma trận trình bày |
| number of minimal generators | số phần tử sinh ít nhất |
| misses $S$ | không giao với $S$ |
| Chinese remainder theorem | định lý phần dư Trung Hoa |
| core; chart; sheet | phần lõi; bản đồ; lá |
| branch point; deck group | điểm rẽ nhánh; nhóm biến đổi phủ |
| line bundle; Jacobian | phân thớ đường thẳng; đa tạp Jacobi |
| modular group / curve / form | nhóm / đường cong / dạng modula |
| cusp (of a Fuchsian group); cusp form | điểm nhọn; dạng cusp |
| hyperelliptic; Klein quartic | siêu eliptic; đường bậc bốn Klein |
| Laurent tails; canonical curve; moduli | đuôi Laurent; đường cong chính tắc; moduli |
| properly discontinuously; period parallelogram | gián đoạn thực sự; hình bình hành chu kỳ |

A7 Chapter 3 (Noetherian and Artinian rings) chose these words. Chains are xích, and the two conditions are the điều kiện dây chuyền tăng and giảm, as in A4. The factors of a chain of modules are thương, and the factors of a product of rings are nhân tử.

| English | Vietnamese |
|---|---|
| fat point; thick (in a direction); embedded point | điểm béo; dày; điểm nhúng |
| maximal chain; chain lemma | xích tối đại; bổ đề xích |
| strong induction; renumbering | quy nạp mạnh; đánh số lại |
| local factors; natural map | nhân tử địa phương; ánh xạ tự nhiên |
| principal ideal ring; graded ring | vành iđêan chính; vành phân bậc |
| Akizuki's theorem; Cohen's theorem; Hopkins-Levitzki theorem | định lý Akizuki; định lý Cohen; định lý Hopkins-Levitzki |
| Krull's principal ideal theorem | định lý iđêan chính của Krull |
| prime power; exactly divides | lũy thừa nguyên tố; là lũy thừa lớn nhất chia hết |
| filtration; subquotient | dãy lọc; thương của môđun con |
| Euclidean algorithm; the tests (of a program) | thuật toán Euclid; các bài kiểm thử |

A7 Chapter 4 (primary decomposition) chose these words. The registry gives phân tích nguyên sơ tối tiểu, iđêan nguyên tố liên kết, iđêan nguyên tố nhúng, thành phần nguyên sơ cô lập, lũy thừa ký hiệu, môđun con nguyên sơ and iđêan bất khả quy.

| English | Vietnamese |
|---|---|
| ideal quotient; primary, $\mathfrak{p}$-primary | thương iđêan; nguyên sơ, $\mathfrak{p}$-nguyên sơ |
| doubled line; staircase | đường thẳng kép; cầu thang |
| splitting tree; leaf; node | cây tách; lá; nút |
| minimal generators; least common multiple | phần tử sinh tối tiểu; bội chung nhỏ nhất |
| prime avoidance; unmixed | tránh nguyên tố; không trộn lẫn |
| modular systems (Macaulay); tract | hệ môđula; chuyên khảo |
| isolated set (of radicals); redundant decomposition | tập cô lập; phân tích thừa |
| primes belonging to $I$ | các iđêan nguyên tố thuộc về $I$ |
| factorial ring; derivative across the line | miền phân tích duy nhất; đạo hàm ngang |

A7 Chapter 5 (integral extensions) chose these words. The registry gives phần tử nguyên, mở rộng nguyên, đại số hữu hạn, bao đóng nguyên, miền đóng nguyên, tính nằm trên, tính đi lên, tính đi xuống and tính không so sánh được. A ramified prime is phân nhánh, as in chỉ số phân nhánh of the registry; rẽ nhánh stays for the branch point of G6.

| English | Vietnamese |
|---|---|
| equation of integral dependence; module-finite | phương trình phụ thuộc nguyên; hữu hạn như môđun |
| algebra of finite type; determinant trick | đại số kiểu hữu hạn; mẹo định thức |
| lies over; residue degree; ramified | nằm trên; bậc thặng dư; phân nhánh |
| discriminant; dual lattice; trace form | biệt thức; dàn đối ngẫu; dạng vết |
| double cover; diagonalizable; clearing denominators | phủ hai lá; chéo hóa được; khử mẫu số |
| normal domain; valuation ring | miền chuẩn tắc; vành định giá |
| Noether normalization; Zariski's lemma | phép chuẩn hóa Noether; bổ đề Zariski |
| $\mathbb{Z}$-span; strict step (Mathlib) | bao tuyến tính trên $\mathbb{Z}$; bước ngặt |
| squarefree; Nullstellensatz | không có nhân tử bình phương; Nullstellensatz |

A7 Chapter 6 (Hilbert's Nullstellensatz) chose these words. The registry gives đại số afin, bổ đề Zariski, định lý không điểm Hilbert (định lý không điểm yếu, mạnh), thủ thuật Rabinowitsch, vành tọa độ, chuẩn hóa Noether and vành Jacobson. The home chapter follows the registry, so the rule of A7 Chapter 2 that Nullstellensatz stays in German ends here: the index gives the German name once, and the running text of A7 Chapters 1 and 2, the front matter and the back matter now say định lý không điểm too. An English book title keeps its word.

| English | Vietnamese |
|---|---|
| certificate; radical membership | chứng chỉ; tiêu chuẩn thuộc căn |
| vanishing ideal; zero locus; closed point | iđêan triệt tiêu; tập không điểm; điểm đóng |
| coordinate functions; linear form; total degree | hàm tọa độ; dạng tuyến tính; bậc toàn phần |
| change of variables; substitution; finite projection | phép đổi biến; phép thế; phép chiếu hữu hạn |
| height; maximal chain; catenary | độ cao; xích tối đại; vành *catenary* |
| Hilbert ring; structure map | vành Hilbert; ánh xạ cấu trúc |
| double contact; doubly exponential; Gaussian elimination | tiếp xúc kép; hàm mũ kép; phép khử Gauss |

A7 Chapter 7 (Krull's principal ideal theorem) chose these words. The registry gives bổ đề tránh nguyên tố, độ cao của một iđêan, định lý iđêan chính Krull and định lý độ cao Krull. Affine is afin from this chapter on.

| English | Vietnamese |
|---|---|
| hypersurface; cylinder; cone over $C$ | siêu mặt; mặt trụ; nón trên $C$ |
| local homomorphism; flat (map); regular local ring | đồng cấu địa phương; phẳng (đồng cấu phẳng); vành địa phương chính quy |
| ideal of definition; nilpotent ideal; coprime | iđêan định nghĩa; iđêan lũy linh; nguyên tố cùng nhau |
| test for unique factorization; up to radicals | tiêu chuẩn phân tích duy nhất; nếu chỉ xét đến căn |
| (2×2) minors; fibre bound | định thức con (cấp 2×2); cận theo thớ |

A7 Chapter 8 (completion and the Artin-Rees lemma) chose these words. The registry gives tôpô $I$-adic, bộ lọc $I$-ổn định, đầy đủ hóa $I$-adic, vành địa phương đầy đủ, đại số Rees, bổ đề Artin-Rees and định lý giao Krull. An algebraic completion is đầy đủ hóa, and the A7 front and back matter now say it too (they said phép bổ sung đầy đủ); the completion of a metric space in N3 stays bổ sung đầy đủ.

| English | Vietnamese |
|---|---|
| I-filtration; induced filtration; shift; truncation | bộ lọc theo $I$; bộ lọc cảm sinh; độ dịch; phần cắt cụt |
| inverse system; inverse limit; coset | hệ ngược; giới hạn ngược; lớp kề |
| associated graded ring; initial form | vành phân bậc liên kết; dạng đầu |
| pseudometric; ultrametric; closed ball | giả mêtric; siêu mêtric; hình cầu đóng |
| monic; simple root; determinant trick; adjugate | monic; nghiệm đơn; mẹo định thức; ma trận phụ hợp |
| idempotent; nonzerodivisor; germs of smooth functions | lũy đẳng; phần tử không là ước của không; mầm các hàm trơn |
| carries; digits; base; Cohen's structure theorem | số nhớ; chữ số; cơ số; định lý cấu trúc của Cohen |

A7 Chapter 9 (Hilbert-Samuel functions and dimension theory) chose these words. The registry gives hàm Hilbert, đa thức Hilbert, chuỗi Hilbert, iđêan định nghĩa, hàm and đa thức Hilbert-Samuel, định lý chiều cho vành địa phương, hệ tham số and bội của vành địa phương. A cusp in A7 is a curve or its point, so it is đường cong lùi or điểm lùi, and not the cusp of a modular group in G6.

| English | Vietnamese |
|---|---|
| node (curve; point); cusp (curve; point) | đường cong nút; điểm nút; đường cong lùi; điểm lùi |
| piece of degree $n$; layer; form | thành phần bậc $n$; tầng; dạng |
| generated in degree $1$; order at the origin; lowest form | được sinh trong bậc $1$; cấp tại gốc tọa độ; dạng bậc thấp nhất |
| tangent cone; cone over $X$; general line | nón tiếp xúc; nón trên $X$; đường thẳng tổng quát |
| leading coefficient; pole of order $r$; numerator | hệ số cao nhất; cực điểm cấp $r$; tử số |
| multiplicity; intersection multiplicity | bội; bội giao |
| Koszul complex; Pascal's rule; cokernel | phức Koszul; quy tắc Pascal; đối hạt nhân |

A7 Chapter 10 (valuation rings and Dedekind domains) chose these words. The registry gives vành định giá, nhóm giá trị, định giá rời rạc, vành định giá rời rạc, phần tử đơn trị hóa, miền Dedekind, iđêan phân, iđêan khả nghịch and nhóm lớp iđêan. The value of a valuation is giá trị, and the number of residue classes of an ideal is its chuẩn.

| English | Vietnamese |
|---|---|
| dominates; ordered abelian group; trivial valuation | trội hơn; nhóm abel sắp thứ tự; định giá tầm thường |
| principal fractional ideal; class group; group of divisor classes | iđêan phân chính; nhóm lớp; nhóm các lớp ước |
| ideal prime factor (Kummer); squarefree | nhân tử nguyên tố lý tưởng; không có ước chính phương |
| Hermite form; short vector; dual basis | dạng Hermite; vectơ ngắn; cơ sở đối ngẫu |
| Steinitz class; Prüfer domain; torsion submodule | lớp Steinitz; miền Prüfer; môđun con xoắn |

A7 Chapter 11 (regular local rings) chose these words. The registry gives vành địa phương chính quy, vành chính quy, chiều nhúng, không gian đối tiếp xúc Zariski, hệ tham số chính quy and tiêu chuẩn Jacobi.

| English | Vietnamese |
|---|---|
| smooth, singular, regular point; singular locus | điểm trơn, kỳ dị, chính quy; tập kỳ dị |
| linear part; leading form; tangent direction | phần tuyến tính; dạng đầu; phương tiếp xúc |
| corner; sheet; branch; simple point | mũi nhọn; lá; nhánh; điểm đơn |
| lift; circular (argument); free resolution | phần tử nâng; luẩn quẩn; giải thức tự do |

A7 Chapter 12 (flatness) chose these words. The registry gives đồng cấu vành phẳng, hệ thức tầm thường, tiêu chuẩn phương trình cho tính phẳng, môđun tự do địa phương and môđun phẳng trung thành.

| English | Vietnamese |
|---|---|
| ideal criterion; local criterion | tiêu chuẩn iđêan; tiêu chuẩn địa phương |
| locally free of rank $r$; constant rank; finitely presented | tự do địa phương có hạng $r$; hạng hằng; có trình bày hữu hạn |
| direct limit; directed set; good (module) | giới hạn thuận; tập định hướng; tốt |
| base; total space; projective family; dimension formula | đáy; không gian toàn phần; họ xạ ảnh; công thức chiều |
| chart of a blow-up; monomial map; multiplicative relation | bản đồ của phép nổ; ánh xạ đơn thức; hệ thức nhân |

A7 Chapter 13 (Gröbner bases) chose these words. The registry gives thứ tự đơn thức, iđêan khởi đầu, thuật toán chia nhiều biến, cơ sở Gröbner (rút gọn), S-đa thức, tiêu chuẩn and thuật toán Buchberger, iđêan khử and đơn thức chuẩn. A leading term, monomial or coefficient is hạng tử, đơn thức or hệ số cao nhất in every chapter of A7, as in A4, and the registry entry leading-term changed from hạng tử dẫn đầu to hạng tử cao nhất with this chapter.

| English | Vietnamese |
|---|---|
| leading term; leading monomial; leading coefficient | hạng tử cao nhất; đơn thức cao nhất; hệ số cao nhất |
| lexicographic; graded; graded reverse lexicographic order | thứ tự từ điển; thứ tự từ điển phân bậc; thứ tự từ điển ngược phân bậc |
| remainder; quotient; standard representation | phần dư; thương; biểu diễn chuẩn |
| ideal membership; radical membership | tính thuộc iđêan; tính thuộc căn |
| cancellation; elimination of variables; staircase | triệt tiêu; khử biến; cầu thang |
| initial form; twisted cubic | dạng khởi đầu; đường bậc ba xoắn |

G6 Chapter 1 (Riemann surfaces and holomorphic maps) chose these words. The running surfaces of the book are the mặt xuyên suốt, as in the front matter. From Chapter 2 on, a ramification point (on the upper surface) is điểm phân nhánh and a branch point (on the lower surface) stays điểm rẽ nhánh; the ramification index is chỉ số phân nhánh.

| English | Vietnamese |
|---|---|
| cut; principal branch | vết cắt; nhánh chính |
| helicoid; univalent | mặt đinh ốc; đơn diệp |
| maximal atlas; local biholomorphism | tập bản đồ tối đại; song chỉnh hình địa phương |
| Möbius band; Prüfer surface | dải Möbius; mặt Prüfer |
| node; punctured plane | điểm nút; mặt phẳng thủng |
| essential singularity; Cayley map | điểm kỳ dị cốt yếu; ánh xạ Cayley |
| line at infinity; affine part | đường thẳng ở vô cực; phần afin |
| conic; cubic; oval | đường cônic; đường bậc ba; ôvan |
| resultant; cellular chain complex; alternating sum | kết thức; phức xích tế bào; tổng đan dấu |
| $j$-invariant; Weierstrass representation; uniformization | bất biến $j$; biểu diễn Weierstrass; đơn trị hóa |
| Perron's method; holomorphic differential | phương pháp Perron; vi phân chỉnh hình |
| relatively compact; critical value; half period | compact tương đối; giá trị tới hạn; nửa chu kỳ |
| Euler's identity; parking garage | đồng nhất thức Euler; bãi đỗ xe nhiều tầng |

G6 Chapter 2 (branched coverings and the Riemann-Hurwitz formula) chose these words. A ramification point lies on the upper surface and is điểm phân nhánh, with chỉ số phân nhánh and (không) phân nhánh; a branch point lies on the lower surface and is điểm rẽ nhánh, with giá trị rẽ nhánh, tập rẽ nhánh and phủ rẽ nhánh. The two words are never mixed. The concepts ramification-point and ramification-index in concepts/G.yaml follow this, and hyperelliptic is siêu eliptic there too.

| English | Vietnamese |
|---|---|
| ramification point; ramification index; unramified | điểm phân nhánh; chỉ số phân nhánh; không phân nhánh |
| branch point; branch value; branch locus | điểm rẽ nhánh; giá trị rẽ nhánh; tập rẽ nhánh |
| standard loops; basepoint; local monodromy | các đường đóng chuẩn; điểm gốc; đơn đạo địa phương |
| signature (of an action); Hurwitz bound; Hurwitz group | ký hiệu (của tác động); cận Hurwitz; nhóm Hurwitz |
| hyperelliptic involution; triangle group; heptagon | phép đối hợp siêu eliptic; nhóm tam giác; hình bảy cạnh |
| eigenline; good points; filling the punctures | đường thẳng riêng; các điểm tốt; lấp các lỗ thủng |
| elementary symmetric functions; evaluation map | các hàm đối xứng sơ cấp; ánh xạ lấy giá trị |
| Poincaré-Volterra theorem; simultaneous conjugation | định lý Poincaré-Volterra; liên hợp đồng thời |
| quotient sphere; fundamental region; right cosets | mặt cầu thương; miền cơ bản; các lớp kề phải |
| centralizer; abelianization; commutator subgroup | tâm hóa tử; abel hóa; nhóm con hoán tử |
| semilocally simply connected; $n$-cycle | nửa địa phương đơn liên; chu trình độ dài $n$ |

G6 Chapter 3 (differential forms on surfaces) chose these words. The registry gives vi phân chỉnh hình, vi phân phân hình, thặng dư của vi phân phân hình, định lý thặng dư trên mặt Riemann compact, chu kỳ của 1-dạng đóng, dạng kiểu (1, 0), dạng kiểu (0, 1) and toán tử Dolbeault.

| English | Vietnamese |
|---|---|
| star operator; pullback; local primitive | toán tử sao; kéo lùi; nguyên hàm địa phương |
| period map; elliptic integral; Abelian integral | ánh xạ chu kỳ; tích phân eliptic; tích phân Abel |
| arithmetic-geometric mean | trung bình cộng-nhân |

G6 Chapter 4 (harmonic differentials and the Hodge decomposition) chose these words. The registry gives vi phân điều hòa, 1-dạng bình phương khả tích, bổ đề Weyl, phân tích Hodge trên mặt compact, vi phân loại hai, vi phân loại ba and nguyên lý Dirichlet. Completion is bổ sung đầy đủ throughout, as in the concept completion, and a lattice is dàn (lưới is a grid). The curl in the exercise after Weyl (1940) is rot, as in N2.

| English | Vietnamese |
|---|---|
| Dirichlet energy; projection theorem; parallelogram law | năng lượng Dirichlet; định lý hình chiếu; đẳng thức hình bình hành |
| pairing; bump form, bump function; radial weight | phép ghép cặp; dạng bướu, hàm bướu; trọng số xuyên tâm |
| logarithmic potential; difference quotient; dipole | thế vị lôgarit; tỉ sai phân; lưỡng cực |
| stream line; source and sink; steady flow | đường dòng; nguồn và hố; dòng chảy dừng |
| minimizing sequence; weak form; weak solution | dãy cực tiểu hóa; dạng yếu; nghiệm yếu |
| discrete model; tolerance; sweep | mô hình rời rạc; dung sai; lượt quét |
| dense; foot of the perpendicular; cutoff function | trù mật; chân đường vuông góc; hàm cắt |
| admissible function; regularity theorem | hàm chấp nhận được; định lý về tính chính quy |

G6 Chapter 5 (divisors and line bundles) chose these words. A line bundle is phân thớ đường, as in the registry entries phân thớ đường chỉnh hình, phân thớ đường của ước and bậc của phân thớ đường; the front and back matter of G6 now say phân thớ đường too, in place of phân thớ đường thẳng, and so does G4. The tautological bundle is phân thớ tự nhiên in every volume, and phân thớ chính tắc is kept for the canonical bundle. The registry entry tautological-bundle and the vi text of G4 Chapter 6 changed from phân thớ chính tắc to phân thớ tự nhiên with this chapter (the canonical line bundle of Milnor and Stasheff, which is the same bundle, is phân thớ đường tự nhiên there).

| English | Vietnamese |
|---|---|
| local equation; tautological bundle; hermitian metric | phương trình địa phương; phân thớ tự nhiên; mêtric Hermite |
| Fubini-Study metric; curvature; common refinement | mêtric Fubini-Study; độ cong; phủ chung mịn hơn |
| frame; covector; base point free | khung; đối vectơ; không có điểm cơ sở |
| rational normal curve; twisted cubic; smooth plane cubic | đường cong hữu tỉ chuẩn tắc; đường bậc ba xoắn; đường bậc ba phẳng trơn |
| chord construction; immersion; embedding | phép dựng bằng dây cung; phép dìm; phép nhúng |
| two to one; affine part; quadric | hai đối một; phần afin; mặt bậc hai |
| discrete valuation; field of functions; gaps | định giá rời rạc; trường các hàm; các khoảng trống |
| skyscraper sheaf; subsheaf; sheaf cohomology | bó chọc trời; bó con; đối đồng điều bó |
| stereographic projection; partial fractions | phép chiếu nổi; phân thức đơn giản |

G6 Chapter 6 (the Riemann-Roch theorem) chose these words. The registry gives bất đẳng thức Riemann, ước đuôi Laurent (Miranda's Laurent tail divisor), đối đồng điều thứ nhất của ước, đối ngẫu Serre, định lý Riemann-Roch, định lý Clifford về các ước đặc biệt, khoảng trống Weierstrass (dãy khoảng trống for the gap sequence) and điểm Weierstrass. A residue pairing is phép ghép cặp thặng dư, and the words of G6 Chapter 5 (phép dìm, phép nhúng, không có điểm cơ sở) carry over.

| English | Vietnamese |
|---|---|
| germ; Laurent tail; obstruction; excess | mầm; đuôi Laurent; vật cản; phần dôi |
| cutoff function; test family; Mittag-Leffler problem | hàm cắt; họ thử; bài toán Mittag-Leffler |
| residue pairing; regular part; weight | phép ghép cặp thặng dư; phần chính quy; trọng số |
| semigroup of pole orders; gap sequence | nửa nhóm các cấp cực điểm; dãy khoảng trống |
| flex; order of contact; Wronskian | điểm uốn; cấp tiếp xúc; định thức Wronski |
| Vandermonde determinant; row operations; leading coefficient | định thức Vandermonde; phép biến đổi hàng; hệ số cao nhất |
| special divisor; fundamental square; unbounded branch | ước đặc biệt; hình vuông cơ bản; nhánh không bị chặn |
| nonsingular cubic; function field; characteristic | đường bậc ba không kỳ dị; trường hàm; đặc số |
| exact sequence; codimension; reciprocity | dãy khớp; đối chiều; luật thuận nghịch |
| alternating sum; nondegenerate; removable singularity | tổng đan dấu; không suy biến; điểm kỳ dị bỏ được |
| Fermat quartic; coordinate points | đường bậc bốn Fermat; các điểm tọa độ |

G6 Chapter 7 (the Abel-Jacobi theorem) chose these words. The Jacobian of a compact Riemann surface is Jacobi của một mặt Riemann compact in its definition, as in the registry, and đa tạp Jacobi elsewhere. The uniformization theorem is định lý đơn trị hóa, as in the registry, N5 and G3, in all of G6 vi now (the front matter and Chapters 1 and 7 said định lý đều hóa before). A cubic is đường bậc ba and a conic is đường cônic, as in the earlier chapters.

| English | Vietnamese |
|---|---|
| canonical basis; normalized basis; positive frame | cơ sở chính tắc; cơ sở chuẩn hóa; khung dương |
| A-periods; B-periods; intersection number | A-chu kỳ; B-chu kỳ; số giao |
| symmetric square; power sums; Newton's identities | bình phương đối xứng; tổng lũy thừa; các hằng đẳng thức Newton |
| octagon; cut open; the cut surface; crossing | hình tám cạnh; cắt mở; mặt bị cắt; giao điểm |
| elliptic logarithm; invariant differential; quotient topology | lôgarit eliptic; vi phân bất biến; tôpô thương |
| Riemann's vanishing theorem; quasi-periodicity; truncated theta series | định lý triệt tiêu Riemann; tính tựa tuần hoàn; chuỗi theta cắt cụt |
| reciprocity formula; chord and tangent rule | công thức thuận nghịch; quy tắc dây cung và tiếp tuyến |

G6 Chapter 8 (algebraic curves) chose these words. The registry gives trường hàm của một mặt Riemann, ước rất dồi dào, đường cong đại số xạ ảnh trơn, ánh xạ chính tắc của một mặt Riemann and công thức giống cho đường cong phẳng. A lattice is dàn, so homothetic lattices are các dàn vị tự, as in the registry entry of T4.

| English | Vietnamese |
|---|---|
| very ample; tower law; leading term | rất dồi dào; công thức tháp; hạng tử cao nhất |
| projective variety; projective closure; complex spaces | đa tạp xạ ảnh; bao đóng xạ ảnh; không gian phức |
| modular curve | đường cong modula |

G6 Chapter 9 (the uniformization theorem) chose these words. The registry gives hàm điều hòa dưới trên một mặt Riemann, họ Perron trên một mặt Riemann, hàm Green của một mặt Riemann, định lý đơn trị hóa, mặt Riemann hyperbolic and mêtric bảo giác.

| English | Vietnamese |
|---|---|
| Poisson modification; comparison principle; local test | hiệu chỉnh Poisson; nguyên lý so sánh; phép thử địa phương |
| closed coordinate disc; envelope; exhaustion | đĩa tọa độ đóng; bao trên; dãy vét cạn |
| domain with a good boundary; point charge; logarithmic pole; dipole function | miền có biên tốt; điện tích điểm; cực lôgarit; hàm lưỡng cực |
| sweep; tolerance; inner point; outer point | lượt quét; dung sai; điểm trong; điểm ngoài |
| geodesic; area element; isometry | đường trắc địa; phần tử diện tích; phép đẳng cự |
| Picard's little theorem; annulus; Jacobian (of a change of variables) | định lý Picard nhỏ; hình vành khăn; định thức Jacobi |

G6 Chapter 10 (Fuchsian groups) chose these words. The registry gives nhóm Fuchs, điểm eliptic của nhóm Fuchs, miền Dirichlet, phép ghép cạnh, định lý Poincaré về đa giác, nhóm tam giác, điểm nhọn của nhóm Fuchs, ký hiệu của nhóm Fuchs, đường cong modula, không gian moduli của mặt Riemann and không gian Teichmüller. A cusp is điểm nhọn everywhere in G6 vi, the front and back matter too; a cusp form stays dạng cusp. A hyperbolic tiling and its tiles are phép lát and viên lát, as in G2; an angle sum is tổng các góc, as in the registry; properly discontinuously is gián đoạn thực sự, as in section 5.12 above.

| English | Vietnamese |
|---|---|
| tiling; tile; geodesic polygon; fundamental polygon | phép lát; viên lát; đa giác trắc địa; đa giác cơ bản |
| vertex cycle; angle sum; point at infinity; bisector | chu trình đỉnh; tổng các góc; điểm ở vô cực; đường trung trực |
| disc coordinate; modular domain; octagon; heptagon | tọa độ đĩa; miền modula; bát giác; thất giác |
| width (of a cusp); basic neighbourhood; congruence group of level $N$ | bề rộng; lân cận cơ sở; nhóm đồng dư mức $N$ |
| weight (of a modular form); holomorphic quadratic differential | trọng số; vi phân bậc hai chỉnh hình |
| marking; marked surface; pair of pants; twist | phép đánh dấu; mặt được đánh dấu; chiếc quần; độ xoắn |
| elliptic, parabolic, hyperbolic, loxodromic (element) | eliptic, parabolic, hyperbolic, loxodromic |
| Chinese remainder theorem | định lý phần dư Trung Hoa |

### 5.13 Lie algebras (A9)

A9 Chapter 1 (Lie algebras and examples) chose these words. The registry gives đại số Lie trên một trường, hằng số cấu trúc, đại số Lie abel, đại số Lie tuyến tính tổng quát, đại số Lie tuyến tính đặc biệt, đại số Lie trực giao, đại số Lie symplectic, đại số Lie Heisenberg, đại số Lie con, iđêan Lie, đại số Lie thương, tâm của đại số Lie, đại số dẫn xuất, đại số Lie đơn, đồng cấu đại số Lie, phép suy dẫn của đại số Lie, phép suy dẫn trong, biểu diễn phụ hợp, biểu diễn của đại số Lie, môđun Lie and môđun Lie bất khả quy.

| English | Vietnamese |
|---|---|
| commutator of matrices; group commutator | hoán tử; hoán tử nhóm |
| anticommutative; associative algebra | phản giao hoán; đại số kết hợp |
| classical algebras; tangent vector | các đại số cổ điển; vectơ tiếp xúc |
| skew-symmetric; alternating | phản đối xứng; thay phiên |
| natural module; trivial module; dual module | môđun tự nhiên; môđun tầm thường; môđun đối ngẫu |
| pure tensor; dual basis | tensor thuần; cơ sở đối ngẫu |
| universal enveloping algebra; universal cover | đại số bao phổ dụng; phủ phổ dụng |
| infinitesimal transformation | phép biến đổi vô cùng bé |

A9 Chapter 2 (the representations of $\mathfrak{sl}_2$) chose these words. The registry gives vectơ nguyên thủy, bộ ba sl2 and công thức Clebsch-Gordan. "Dây" is the string of a primitive vector, and "hình móc" is a hook of cells, because "móc" is the bracket.

| English | Vietnamese |
|---|---|
| weight; weight space; weight diagram | trọng; không gian trọng; biểu đồ trọng |
| multiplicity (of a weight); parity | bội; tính chẵn lẻ |
| highest weight vector; maximal vector | vectơ trọng cao nhất; vectơ cực đại |
| ladder; ladder operator; string | chiếc thang; toán tử bậc thang; dây |
| irreducible summand; complement | hạng tử bất khả quy; phần bù |
| unimodal; antichain | đơn đỉnh; phản xích |
| principal triple; central operator | bộ ba chính; toán tử trung tâm |
| Casimir element; Verma module | phần tử Casimir; môđun Verma |
| hook; box (of partitions) | hình móc; hộp |
| Hermite reciprocity | luật thuận nghịch Hermite |
| spin; angular momentum; full turn | spin; mômen động lượng; vòng quay trọn |

A9 Chapter 3 (solvable and nilpotent algebras) chose these words. The registry gives dãy dẫn xuất của đại số Lie, đại số Lie giải được, căn của đại số Lie, dãy tâm dưới của đại số Lie, đại số Lie lũy linh, phần tử ad-lũy linh, định lý Engel, định lý Lie and đại số Lie nửa đơn.

| English | Vietnamese |
|---|---|
| bracket; subalgebra; central | móc; đại số con; nằm trong tâm |
| derived length; lower central length | độ dài dẫn xuất; độ dài tâm dưới |
| strictly upper triangular | tam giác trên ngặt |
| matrix unit; level of a matrix unit | đơn vị ma trận; mức |
| common eigenvector; eigenline | vectơ riêng chung; đường thẳng riêng |
| invariance lemma; weight space | bổ đề bất biến; không gian trọng |
| codimension; preimage | đối chiều; nghịch ảnh |
| irreducible module; natural module | môđun bất khả quy; môđun tự nhiên |
| weakly closed; cyclic shift | đóng yếu; phép dịch vòng |
| derivation; trace form | phép suy dẫn; dạng vết |
| Cartan subalgebra; Cartan's criteria | đại số con Cartan; tiêu chuẩn Cartan |
| Levi splitting; complete reducibility | sự tách Levi; tính hoàn toàn khả quy |
| solvable by quadrature | giải được bằng cầu phương |

A9 Chapter 4 (the Killing form and Cartan's criteria) chose these words. The registry gives dạng vết, dạng song tuyến bất biến, dạng Killing, tiêu chuẩn Cartan cho tính giải được and tiêu chuẩn Cartan cho tính nửa đơn. "Căn" is the radical of a form ($\operatorname{rad} \kappa$) and the radical of an algebra ($\operatorname{Rad} L$); the text gives the symbol with the word.

| English | Vietnamese |
|---|---|
| orthogonal space of an ideal | không gian trực giao của một iđêan |
| trace lemma; test operator | bổ đề vết; toán tử thử |
| simple ideal; restriction | iđêan đơn; thu hẹp |
| real form; negative definite | dạng thực; xác định âm |
| complex span | không gian sinh phức |
| conjugation; automorphism | phép liên hợp; tự đẳng cấu |
| companion matrix; algebraically independent | ma trận đồng hành; độc lập đại số |

A9 Chapter 5 (semisimple algebras and Weyl's theorem) chose these words. The registry gives phân tích Jordan trừu tượng, phần tử nửa đơn của đại số Lie, phần tử Casimir and định lý Weyl về tính hoàn toàn khả quy.

| English | Vietnamese |
|---|---|
| semisimple part; nilpotent part | phần nửa đơn; phần lũy linh |
| faithful module; trivial module | môđun trung thành; môđun tầm thường |
| submodule of codimension one | môđun con có đối chiều một |
| invariant complement; projection | phần bù bất biến; phép chiếu |
| Whitehead's first / second lemma | bổ đề thứ nhất / thứ hai của Whitehead |
| Levi's theorem; Ado's theorem | định lý Levi; định lý Ado |
| averaging over a group | lấy trung bình trên một nhóm |
| unitary trick; simply connected | thủ thuật unita; đơn liên |
| hermitian inner product; skew-hermitian | tích trong Hermite; phản Hermite |

A9 Chapter 6 (Cartan subalgebras and the root space decomposition) chose these words. The registry gives đại số con xuyến, trọng của môđun, không gian trọng, đại số con Cartan, nghiệm của đại số Lie, không gian nghiệm, phân tích không gian nghiệm, đối nghiệm and dây nghiệm. "Nghiệm" is a root of a Lie algebra, as in "hệ nghiệm"; it is also the root of an equation, which is where the name comes from.

| English | Vietnamese |
|---|---|
| maximal toral subalgebra | đại số con xuyến tối đại |
| centralizer; normalizer | tâm hóa tử; chuẩn hóa tử |
| root vector; string through a root | vectơ nghiệm; dây qua một nghiệm |
| multiplicity; parity | bội; tính chẵn lẻ |
| matrix unit; common eigenvector | đơn vị ma trận; vectơ riêng chung |
| rank of a semisimple Lie algebra | hạng của đại số Lie nửa đơn |
| conjugacy theorem | định lý liên hợp |
| reflection; hyperplane | phép phản xạ; siêu phẳng |
| real span; euclidean space | không gian sinh thực; không gian euclid |

A9 Chapter 7 (root systems) chose these words. The registry gives hệ nghiệm, hạng của hệ nghiệm, hệ nghiệm đối ngẫu, cơ sở của hệ nghiệm, nghiệm đơn, nghiệm dương, buồng Weyl, chiều cao của nghiệm, dàn nghiệm and hệ nghiệm bất khả quy. In prose a base is "cơ sở nghiệm", so that it is not mixed up with a basis of the vector space, "cơ sở".

| English | Vietnamese |
|---|---|
| fundamental chamber; regular vector | buồng cơ bản; vectơ chính quy |
| mirror; sector | gương; hình quạt |
| half plane; half space | nửa mặt phẳng; nửa không gian |
| orthogonal union; disjoint union | hợp trực giao; hợp rời |
| decomposable root; reducible root system | nghiệm phân tích được; hệ nghiệm khả quy |
| reduced; crystallographic | thu gọn; tinh thể học |
| pairing; root string without gaps | phép ghép cặp; dây nghiệm không có chỗ trống |
| neighbor (of a root) | nghiệm kề |
| cuboctahedron | khối lập phương-bát diện |
| dihedral group | nhóm nhị diện |

A9 Chapter 8 (the Weyl group) chose these words. The registry gives nhóm Weyl, phép phản xạ đơn, độ dài trong nhóm Weyl, phần tử dài nhất của nhóm Weyl and số Coxeter của hệ nghiệm. "Từ" is a word in the simple reflections and "chữ cái" is a letter of it, as in Chapter 10. "Cấp" is the order of a group or of an element.

| English | Vietnamese |
|---|---|
| inversion | nghịch thế |
| deletion condition | điều kiện xóa |
| to act freely / transitively | tác động tự do / bắc cầu |
| orbit; stabilizer | quỹ đạo; nhóm con ổn định |
| presentation of a group | phép trình bày của nhóm |
| product of all simple reflections | tích của mọi phép phản xạ đơn |
| exceptional types | các kiểu ngoại lệ |
| closed chamber | buồng đóng |

A9 Chapter 9 (Dynkin diagrams and the classification) chose these words. The registry gives ma trận Cartan, đồ thị Coxeter, sơ đồ Dynkin, tập chấp nhận được, nghiệm cao nhất, hệ thức Serre, định lý Serre về phần tử sinh và hệ thức, đại số Lie ngoại lệ and phân loại các đại số Lie đơn.

| English | Vietnamese |
|---|---|
| vertex; neighbor (of a vertex) | đỉnh; đỉnh kề |
| single / double / triple edge; multiple edge | cạnh đơn / kép / ba; cạnh bội |
| stroke (of an edge); arrow | nét; mũi tên |
| chain; branch; branch vertex | xích; nhánh; đỉnh rẽ nhánh |
| center of a tree; to contract | tâm của cây; co lại |
| renumbering | phép đánh số lại |
| leading principal minor | định thức con chính dẫn đầu |
| type; finite type | kiểu; kiểu hữu hạn |
| half integer (of a coordinate) | nửa nguyên |
| folding; to fold | phép gập; gập |
| isomorphism theorem | định lý đẳng cấu |
| exponents of a Weyl group | số mũ của nhóm Weyl |
| path algebra; dimension vector | đại số đường đi; vectơ số chiều |
| indecomposable representation | biểu diễn không phân tích được |

A9 Chapter 10 (the universal enveloping algebra and the PBW theorem) chose these words. The registry gives đại số bao phổ dụng, đại số lọc, đại số phân bậc liên kết, định lý Poincaré-Birkhoff-Witt, cơ sở PBW and đại số Lie tự do.

| English | Vietnamese |
|---|---|
| filtration; to filter | phép lọc; lọc |
| ordered monomial; word; letter | đơn thức có thứ tự; từ; chữ cái |
| leading term; homogeneous part | hạng tử cao nhất; phần thuần nhất |
| antiautomorphism; central element | phản tự đẳng cấu; phần tử nằm trong tâm |
| rewriting; wrong pair | viết lại; cặp sai thứ tự |
| generators and relations; presentation | phần tử sinh và hệ thức; phép trình bày |
| primitive word; up to rotation | từ nguyên thủy; sai khác một phép dịch vòng |
| Witt's formula; Hall basis | công thức Witt; cơ sở Hall |
| resolution; cohomology of a Lie algebra | giải thức; đối đồng điều của đại số Lie |
| defect of a path of swaps | độ lệch của một đường đi gồm các phép đổi chỗ |

A9 Chapter 11 (highest weight modules) chose these words. The registry gives dàn trọng, trọng cơ bản, trọng trội, vectơ trọng cao nhất, môđun trọng cao nhất, môđun Verma and hàm phân hoạch Kostant. "Trội" alone is the adjective dominant.

| English | Vietnamese |
|---|---|
| highest weight | trọng cao nhất |
| root lattice; coset of a lattice | dàn nghiệm; lớp kề của dàn |
| maximal submodule; irreducible quotient | môđun con tối đại; thương bất khả quy |
| spin module; vector module | môđun spin; môđun vectơ |
| chain of steps (between weights) | xích các bước |

A9 Chapter 12 (the Weyl character formula) chose these words. The registry gives đặc trưng hình thức, vectơ Weyl, mẫu thức Weyl, đồng nhất thức mẫu thức, đặc trưng vô cùng bé, định lý Harish-Chandra, công thức Freudenthal, công thức đặc trưng Weyl and công thức số chiều Weyl.

| English | Vietnamese |
|---|---|
| group ring of the weight lattice | vành nhóm của dàn trọng |
| strictly dominant | trội ngặt |
| alternating element; alternating sum | phần tử phản đối xứng; tổng đan dấu |
| numerator; denominator | tử thức; mẫu thức |
| shell (of weights) | lớp vỏ |
| from the top down | từ trên xuống |
| to act by a scalar / as a number | tác động bằng một vô hướng / như một số |
| depth of a weight | độ sâu của một trọng |
| recursion | công thức truy hồi |
| maximal torus; integration formula | hình xuyến tối đại; công thức tích phân |

### 5.14 Classical mechanics (C8)

The front matter of C8 chose these words. "Lagrangian" (the function $L$ on $TQ$, C8 Chapter 2) stays as it is, because "hàm Lagrange" is the Lagrange function of N2. "Tác động" is the action of a group, and "tác dụng" is the action integral.

| English | Vietnamese |
|---|---|
| Lagrangian; Hamiltonian function | Lagrangian; hàm Hamilton |
| Hamiltonian vector field / flow / system | trường vectơ / dòng / hệ Hamilton |
| action; action variables | tác dụng; biến tác dụng |
| angle variables; action-angle variables | biến góc; biến tác dụng-góc |
| momentum; angular momentum | động lượng; mômen động lượng |
| momentum map (C8); moment map (G16) | ánh xạ động lượng; ánh xạ mômen |
| Poisson bracket; Legendre map | móc Poisson; ánh xạ Legendre |
| conserved quantity; equations of motion | đại lượng bảo toàn; phương trình chuyển động |
| phase space; configuration space | không gian pha; không gian cấu hình |
| constraint; cyclic coordinate | ràng buộc; tọa độ cyclic |
| stationary curve; stationary rotation | đường cong dừng; phép quay dừng |
| normal mode; normal frequency | dao động chuẩn; tần số chuẩn |
| harmonic oscillator; parametric resonance | dao động tử điều hòa; cộng hưởng tham số |
| double pendulum; spherical pendulum | con lắc kép; con lắc cầu |
| rigid body; heavy symmetric top; polhode | vật rắn; con quay đối xứng nặng; đường polhode |
| angular velocity | vận tốc góc |
| canonical map / transformation | ánh xạ / phép biến đổi chính tắc |
| generating function; separation of variables | hàm sinh; tách biến |
| symplectic integrator | phương pháp tích phân symplectic |
| reduction by a symmetry | phép rút gọn bằng một phép đối xứng |
| torus; quasi-periodic; integrable system | xuyến; tựa tuần hoàn; hệ khả tích |
| averaging; adiabatic invariant | trung bình hóa; bất biến đoạn nhiệt |
| small divisors; kicked rotor | mẫu số nhỏ; rôto bị kích |
| Poincaré's recurrence theorem | định lý hồi quy Poincaré |
| non-squeezing theorem | định lý không nén được |
| running system | hệ xuyên suốt |
| running orbit; running units (Chapter 1) | quỹ đạo xuyên suốt; các đơn vị xuyên suốt |
| frame; closed system; event | hệ quy chiếu; hệ kín; sự kiện |
| torque; turning point (of a motion) | mômen lực; điểm quay lại |
| semi-major / semi-minor axis | bán trục lớn / bán trục nhỏ |
| nearest / farthest point (of an orbit) | điểm gần nhất / điểm xa nhất |
| eccentric anomaly; mean anomaly; mean motion | dị thường tâm sai; dị thường trung bình; chuyển động trung bình |
| orbit elements; escape speed; impact parameter | các yếu tố quỹ đạo; tốc độ thoát; tham số va chạm |
| law of areas; Binet's equation | định luật diện tích; phương trình Binet |
| pendulum bob; rod; bead; hoop (Chapter 2) | quả nặng; thanh; hạt cườm; vòng |
| ideal constraint; constraint force; tension | ràng buộc lý tưởng; lực ràng buộc; lực căng |
| turning frame; rate (of a turn) | hệ quy chiếu quay; tốc độ quay |
| Coriolis force; centrifugal force | lực Coriolis; lực ly tâm |
| lift (of a curve to $TQ$); second-order field | đường nâng; trường vectơ cấp hai |
| energy function; residual; drift | hàm năng lượng; phần dư; sự trôi |
| electric / magnetic field; charge; electric potential | điện trường / từ trường; điện tích; thế điện |
| pulley; cart; cheek (of a pendulum clock) | ròng rọc; xe; má |
| curve of fastest descent; cycloid (Chapter 3) | đường đoản thời; đường xicloit |
| variation with fixed ends; stationary curve | biến phân với hai đầu cố định; đường cong dừng |
| action functional; conjugate point | phiếm hàm tác dụng; điểm liên hợp |
| normal mode; normal frequency; zero mode (Chapter 4) | dao động chuẩn; tần số chuẩn; dao động không |
| coupled oscillators; beats; stiffness (of a spring) | các dao động tử ghép; hiện tượng phách; độ cứng |
| parametric resonance; monodromy matrix | cộng hưởng tham số; ma trận đơn đạo |
| cyclic coordinate; tangent lift (Chapter 5) | tọa độ cyclic; nâng tiếp xúc |
| momentum map; Routh's function; mechanical similarity | ánh xạ động lượng; hàm Routh; đồng dạng cơ học |
| body frame; space frame (Chapter 6) | hệ quy chiếu gắn với vật; hệ quy chiếu không gian |
| inertia tensor; principal moment of inertia | tensor quán tính; mômen quán tính chính |
| heavy top; Lagrange top; sleeping top | con quay nặng; con quay Lagrange; con quay ngủ |
| precession; regular precession; nutation; cusp (of a path) | tiến động; tiến động đều; chương động; điểm lùi |
| polhode; herpolhode; flip (of a thrown book) | đường polhode; đường herpolhode; lần lật |
| phase portrait; level curve; separatrix (Chapter 7) | chân dung pha; đường mức; đường phân lưu |
| hyperregular Lagrangian; energy function | Lagrangian siêu chính quy; hàm năng lượng |
| swings; rotations (of a pendulum) | dao động; chuyển động quay |
| shear; fold | phép trượt; nếp gấp |
| symplectic matrix; cotangent lift (Chapter 8) | ma trận symplectic; nâng đối tiếp xúc |
| explicit Euler; symplectic Euler (in figures) | Euler hiện; Euler symplectic |
| wave front; ray; envelope (Chapter 9) | mặt sóng; tia; hình bao |
| complete integral; stationary equation | tích phân đầy đủ; phương trình dừng |
| principal function; characteristic function | hàm chính; hàm đặc trưng |
| nested chain; two fixed centers | chuỗi lồng nhau; hai tâm cố định |
| ascending node; radial period | điểm nút lên; chu kỳ của khoảng cách đến tâm |
| integrals in involution (Chapter 10) | các tích phân đầu giao hoán Poisson |
| regular component; orbit map; stabilizer | thành phần chính quy; ánh xạ quỹ đạo; nhóm con ổn định |
| lattice; cell (of a lattice) | dàn; ô |
| resonant / nonresonant vector | vectơ cộng hưởng / không cộng hưởng |
| time average; space average | trung bình theo thời gian; trung bình theo không gian |
| arithmetic-geometric mean; modulus; node (of a quadrature rule) | trung bình cộng-nhân; môđun; điểm nút |
| rosette orbit; ring (in the plane) | quỹ đạo hình hoa thị; vành |
| kick; perturbation; secular term (Chapter 11) | cú kích; nhiễu; số hạng trường kỳ |
| averaging principle; averaged potential | nguyên lý trung bình hóa; thế lấy trung bình |
| homological equation; Diophantine | phương trình đồng điều; Diophantus |
| invariant circle; island; annulus | đường tròn bất biến; đảo; hình vành khăn |
| twist map; twist theorem; return map | ánh xạ xoắn; định lý xoắn; ánh xạ quay về |
| overlap (of resonances); Arnold diffusion | sự chồng lấn; khuếch tán Arnold |
| slab; strip; gap; layer | tấm; dải; khe; lớp |
| golden number; pigeonhole principle | tỉ số vàng; nguyên lý chuồng bồ câu |

"Inertia tensor" is tensor quán tính, not tenxơ quán tính, because all other tensor terms of the registry use the spelling "tensor".

### 5.15 Fourier analysis (N8)

N8 Chapter 5 chose these words. "Trapezoid rule" is công thức hình thang, as in the registry. "Rapidly decreasing" (the Schwartz condition) is giảm nhanh, a registry form of the Schwartz space.

| English | Vietnamese |
|---|---|
| transform; inverse transform | biến đổi, phép biến đổi; biến đổi ngược |
| translation; modulation; dilation | phép tịnh tiến; phép điều biến; phép co giãn |
| decay (of a transform); smoothness | sự giảm; độ trơn |
| box, triangle (functions) | hàm hộp, hàm tam giác |
| Gaussian; Cauchy density | hàm Gauss; mật độ Cauchy |
| half-width; step count | nửa độ rộng; số bước |
| envelope; truncated integral | đường bao; tích phân bị cắt |
| improper integral; Dirichlet integral | tích phân suy rộng; tích phân Dirichlet |
| Schwartz seminorm; tempered distribution | nửa chuẩn Schwartz; phân bố ôn hòa |
| compact support; mollifier; smoothing kernel | giá compact; hàm làm trơn; nhân làm trơn |
| Gaussian means; round trip | trung bình Gauss; cả lượt đi và về |
| uncertainty principle; characteristic function | nguyên lý bất định; hàm đặc trưng |

N8 Chapter 6 chose these words. "Dominated convergence" is hội tụ bị trội and "approximate identity" is đơn vị xấp xỉ, as in the registry.

| English | Vietnamese |
|---|---|
| multiplication formula; Fourier inversion | công thức nhân; phép nghịch đảo Fourier |
| autocorrelation; energy spectrum | hàm tự tương quan; phổ năng lượng |
| multiplier (of an operator) | hàm nhân |
| kernel (of an integral) | nhân |
| principal value | giá trị chính |
| Rodrigues' formula; generating function | công thức Rodrigues; hàm sinh |
| three-term recurrence; raising operator | hệ thức truy hồi ba số hạng; toán tử nâng chỉ số |
| harmonic oscillator; chirp | dao động tử điều hòa; hàm chirp |
| conjugate exponent; interpolation | số mũ liên hợp; phép nội suy |
| strict (inequality) | ngặt |
| overflow; underflow | tràn số; tràn dưới |

N8 Chapter 7 chose these words. The theta law is "quy luật biến đổi của hàm theta", and "functional equation" stays for zeta. A frequency that sampling moves into the band "bị gập lại", in agreement with C1.

| English | Vietnamese |
|---|---|
| copy (of a function, moved by an integer) | bản tịnh tiến |
| folding of frequencies; aliasing formula | sự gập các tần số; công thức chồng phổ |
| hexagonal lattice; cell | dàn lục giác; ô |
| sample; sampling point; sampling series | mẫu; điểm lấy mẫu; chuỗi lấy mẫu |
| reconstruction; rate | dựng lại; tốc độ |
| quadratic Gauss sum; parity | tổng Gauss bậc hai; tính chẵn lẻ |
| tent; bump | hàm lều; bướu |
| cardinal function (Whittaker) | hàm chính yếu |
| Dirac comb | lược Dirac |

N8 Chapter 8 chose these words. A tempered distribution is "phân bố ôn hòa", the registry form, and the front and back pages of N8 and N7 and the notes of N8 now use it too. A distribution is always "phân bố", never "phân phối", which stays for probability.

| English | Vietnamese |
|---|---|
| function of temperate growth; polynomial growth | hàm tăng ôn hòa; độ tăng đa thức |
| pairing (of a distribution with a test function) | phép ghép cặp |
| move an operation to the test function | chuyển phép toán sang hàm thử |
| damped function | hàm tắt dần |
| comb; delta; unit mass | lược; delta; khối lượng đơn vị |
| fundamental solution; Bessel potential | nghiệm cơ bản; thế vị Bessel |
| support away from 0 | giá tránh 0 |
| structure theorem | định lý cấu trúc |

N8 Chapter 9 chose these words. The registry gives đặc trưng của nhóm abel hữu hạn, nhóm đối ngẫu của nhóm abel hữu hạn, biến đổi Fourier trên nhóm abel hữu hạn, đặc trưng Dirichlet, biến đổi Walsh-Hadamard and thuật toán Cooley-Tukey.

| English | Vietnamese |
|---|---|
| plain sum; mean | tổng không có thừa số; trung bình |
| clock (as a picture of Z/NZ); wave | mặt đồng hồ; sóng |
| residue class; unit modulo q | lớp đồng dư; phần tử khả nghịch modulo q |
| primes in arithmetic progressions | số nguyên tố trong cấp số cộng |
| Plancherel's identity; inversion | đẳng thức Plancherel; công thức nghịch đảo |
| circulant matrix | ma trận tuần hoàn (as in A2) |
| random walk; lazy walk; mixing time | bước ngẫu nhiên; bước đi lười; thời gian trộn |
| radix-2 transform; in place; pass | biến đổi cơ số 2; tại chỗ; lượt |
| discrete cosine transform | biến đổi côsin rời rạc (the registry form) |
| carry (in a multiplication) | nhớ, số nhớ |
| double dual | đối ngẫu lần hai, đối ngẫu của đối ngẫu |

N8 Chapter 10 chose these words. The registry gives nhóm abel compact địa phương, nhóm đường tròn, đối ngẫu Pontryagin, biến đổi Fourier trên nhóm abel compact địa phương, hàm xác định dương and định lý đối ngẫu Pontryagin.

| English | Vietnamese |
|---|---|
| LCA group | nhóm LCA; in full nhóm abel compact địa phương |
| character; trivial character | đặc trưng; đặc trưng tầm thường |
| dual measure; mass of a point | độ đo đối ngẫu; khối lượng của một điểm |
| translate; translation-invariant | tịnh tiến; bất biến qua phép tịnh tiến |
| vanishes at infinity | triệt tiêu tại vô cùng |
| positive definite (function) | xác định dương |
| multiplication formula; inversion formula | công thức nhân; công thức nghịch đảo |
| tent function; box function | hàm lều; hàm hộp |
| annihilator; coset | linh hóa tử; lớp kề |
| lattice; dual lattice | dàn; dàn đối ngẫu |
| tube lemma; partition of unity | bổ đề ống; phân hoạch đơn vị |
| mixed radix | hệ cơ số hỗn hợp |
| law (of a random variable); characteristic function | phân phối; hàm đặc trưng |
| p-adic number | số p-adic |

N8 Chapter 11 chose these words. The registry gives nguyên lý bất định Heisenberg and biến đổi Fourier thời gian ngắn. The equality case of an inequality is "trường hợp dấu bằng".

| English | Vietnamese |
|---|---|
| spread; mean (of a density) | độ phân tán; trung bình |
| sector; quadrant; upper half plane | hình quạt; góc phần tư; nửa mặt phẳng trên |
| window; spectrogram | cửa sổ; phổ đồ |
| time-frequency atom | nguyên tử thời gian-tần số |
| creation / annihilation operator | toán tử sinh / toán tử hủy |
| harmonic oscillator; level | dao động tử điều hòa; mức |
| chirp; tone; hertz | hàm chirp; âm; héc |
| spike; tolerance | đỉnh nhọn; dung sai |

N8 Chapter 12 chose these words. The registry gives nhân nhiệt and nhân tử Fourier. A multiplier is "nhân tử", and Chapters 6 and 8 now use it too, in place of "hàm nhân".

| English | Vietnamese |
|---|---|
| free Schrödinger equation; wave equation | phương trình Schrödinger tự do; phương trình sóng |
| Poisson kernel for the half-plane; conjugate function | nhân Poisson cho nửa mặt phẳng; hàm liên hợp |
| data; boundary values | dữ kiện; giá trị biên |
| solution that runs backwards | nghiệm đi ngược thời gian |
| smoothing; steady temperature | làm trơn; nhiệt độ dừng |
| front; sharp front; Huygens' principle | mặt sóng; mặt sóng sắc; nguyên lý Huygens |
| wave packet; standing wave | bó sóng; sóng dừng |
| dispersion; dispersive bound | sự tán sắc; cận tán sắc |
| bump; corner; jump | bướu; điểm gãy; bước nhảy |
| separation of variables; pure transport | tách biến; chuyển dời thuần túy |
| elliptic | eliptic |

### 5.16 Coding theory (D5)

Chapters 1 and 2 of D5 chose these words. The registered concepts are in `concepts/D.yaml`.

| English | Vietnamese |
|---|---|
| sender; receiver; wire | bên gửi; bên nhận; đường dây |
| place (of a word); flip a bit | vị trí; lật bit |
| crossover / erasure probability | xác suất lật / xác suất xóa |
| repetition code; parity code | mã lặp; mã chẵn lẻ |
| even weight code | mã trọng số chẵn |
| extended Hamming code; tetracode | mã Hamming mở rộng; tetracode |
| majority vote | bỏ phiếu theo đa số |
| nearest codeword / maximum likelihood decoding | giải mã theo từ mã gần nhất / hợp lý cực đại |
| decoder; list decoder | bộ giải mã; bộ giải mã danh sách |
| capacity; converse | dung lượng; phần đảo |
| bound (noun); Singleton / Hamming / Gilbert-Varshamov bound | cận; cận Singleton / Hamming / Gilbert-Varshamov |
| perfect code | mã hoàn hảo |
| systematic form; doubly even | dạng hệ thống; chẵn kép |
| syndrome decoding; leader | giải mã bằng hội chứng; đại diện |
| information set decoding; guess | giải mã theo tập thông tin; lần đoán |
| three-dimensional matching | bài toán ghép bộ ba |
| NP-hard; NP-complete | NP-khó; NP-đầy đủ |

D5 Chapter 3 chose these words.

| English | Vietnamese |
|---|---|
| trivial perfect code | mã hoàn hảo tầm thường |
| redundancy | độ dư |
| proportional vectors | vectơ tỉ lệ với nhau |
| class (of vectors) | lớp |
| unit word; check letter | từ đơn vị; chữ cái kiểm tra |
| bordered circulant; matrix of signs | ma trận tuần hoàn có viền; ma trận dấu |
| weight distribution; equidistant | phân bố trọng số; cách đều |
| regular simplex; regular tetrahedron | đơn hình đều; tứ diện đều |
| complete decoder; inner code | bộ giải mã đầy đủ; mã trong |
| probe; football pool | tàu thăm dò; trò cá cược bóng đá |
| discriminant; Lloyd's theorem | biệt thức; định lý Lloyd |
| squares modulo $p$ | các bình phương modulo $p$ |
| design; Steiner system | thiết kế; hệ Steiner |

D5 Chapter 4 (bounds) chose these words. The registry gives cận Singleton, mã MDS, cận Hamming, cận Plotkin, cận Gilbert-Varshamov and họ mã tốt tiệm cận. The registry said chặn for these bounds until this chapter; it now says cận, as the D5 lead asked, forms included (cận xếp cầu, cận GV, cận Varshamov). By the coordinator's decision, the other named bounds of concepts/D.yaml say cận too: cận điểm yên ngựa (D2 Chapter 11) and cận Caro-Wei (D3 Chapter 8, D4 Chapter 1), which said chặn.

| English | Vietnamese |
|---|---|
| maximum distance separable code; MDS conjecture | mã tách được khoảng cách cực đại; giả thuyết MDS |
| upper / lower bound; meet the bound; true value | cận trên / cận dưới; đạt cận; giá trị đúng |
| sphere packing bound; Elias-Bassalygo bound | cận xếp cầu; cận Elias-Bassalygo |
| linear programming bound | cận quy hoạch tuyến tính |
| greedy choice; greedy code (lexicode) | cách chọn tham lam; mã tham lam |
| (column) separates pairs; free (column) | (cột) tách các cặp; (cột) tự do |
| average distance; error term | khoảng cách trung bình; số hạng sai số |
| explicit good codes; algebraic curve | các mã tốt tường minh; đường cong đại số |
| short words (of a random code, small weight) | các từ có trọng số nhỏ |
| storage system; preprint | hệ thống lưu trữ; bản thảo |

D5 Chapter 5 (finite fields for coding) chose these words. The registry gives đa thức nguyên thủy trên trường hữu hạn, lôgarit Zech, lớp kề chia đường tròn, cơ sở đối ngẫu theo vết, biến đổi Fourier trên trường hữu hạn and tìm kiếm Chien. The primitive polynomial of A4 (content 1) stays đa thức nguyên bản, apart from the finite-field sense đa thức nguyên thủy.

| English | Vietnamese |
|---|---|
| repeated squaring; linear complexity | phép bình phương liên tiếp; độ phức tạp tuyến tính |
| normal basis; trace; dual basis | cơ sở chuẩn tắc; vết; cơ sở đối ngẫu |
| addition and subtraction logarithms | lôgarit cộng và lôgarit trừ |
| Blahut's theorem; Delsarte's theorem | định lý Blahut; định lý Delsarte |
| closed under rotation; reversed polynomial | đóng với phép quay; đa thức đảo ngược |
| convolution becomes a product; inverse transform | tích chập trở thành tích; phép biến đổi ngược |
| leading term | hạng tử cao nhất |
| state; period; cycle (of a shift register) | trạng thái; chu kỳ; chu trình |
| package; tests; unitary | gói; phép thử; unita |

D5 Chapter 6 (cyclic codes) chose these words. The registry gives mã cyclic, đa thức sinh, đa thức kiểm tra, cụm lỗi (a cyclic burst is cụm lỗi cyclic), tập xác định của mã cyclic, lũy đẳng sinh and mã thặng dư bậc hai. A cyclic code is mã cyclic, not mã vòng, as the D5 lead decided: it goes with nhóm cyclic and môđun cyclic, and vòng already names a cycle and a ring. The registry entries changed with this chapter. The fixed name of the CRC keeps its usual word: phép kiểm tra dư thừa vòng (CRC).

| English | Vietnamese |
|---|---|
| cyclic shift; multiplier $\mu_u$; zeros of a code | phép dịch vòng; phép nhân vị trí; không điểm |
| cell (of a register); XOR gate; circuit | ô nhớ; cổng XOR; mạch |
| check bits; remainder; reversed generator polynomial | bit kiểm tra; số dư; đa thức sinh đảo ngược |
| minimal ideal; unit (of a ring); monic divisor | iđêan tối tiểu; phần tử khả nghịch; ước monic |
| non-squares modulo $p$; least odd weight | các phần tử không phải bình phương modulo $p$; trọng số lẻ nhỏ nhất |
| full space; zero code; Mathieu group | toàn không gian; mã không; nhóm Mathieu |
| square root bound; Euler's criterion; quadratic reciprocity | cận căn bậc hai; tiêu chuẩn Euler; luật thuận nghịch bậc hai |

D5 Chapter 7 (Reed-Solomon and BCH codes) chose these words. The registry gives mã giá trị, mã Reed-Solomon, mã Reed-Solomon tổng quát, cận BCH, mã BCH, khoảng cách thiết kế, mã con trên trường con, mã nối tiếp and mã xen kẽ.

| English | Vietnamese |
|---|---|
| evaluation map; multiplier (of a column); run of exponents | ánh xạ lấy giá trị; hệ số nhân; dãy số mũ liên tiếp |
| start b of a BCH code; step | số mũ đầu; bước nhảy |
| outer code; inner code; ensemble of Wozencraft | mã ngoài; mã trong; tập hợp Wozencraft |
| alternant code; Goppa code; algebraic geometry codes | mã alternant; mã Goppa; mã hình học đại số |
| convolutional code; extractor; erasure | mã chập; bộ trích xuất; lỗi xóa |
| telemetry; compact disc; frame; delay | dữ liệu đo xa; đĩa compact; khung; độ trễ |
| geometric sum; transform | tổng cấp số nhân; phép biến đổi |

D5 Chapter 8 (decoding Reed-Solomon codes) chose these words. The registry gives giải mã khoảng cách giới hạn (bán kính giải mã duy nhất), thuật toán Berlekamp-Welch, đa thức định vị lỗi, đa thức tính giá trị lỗi, phương trình khóa, độ phức tạp tuyến tính and thuật toán Berlekamp-Massey.

| English | Vietnamese |
|---|---|
| location (of an error); discrepancy; Forney's formula | số định vị; độ lệch; công thức Forney |
| linear feedback shift register; connection polynomial; feedback polynomial | thanh ghi dịch phản hồi tuyến tính; đa thức kết nối; đa thức phản hồi |
| reversed polynomial; initial state; shortest register | đa thức đảo ngược; trạng thái đầu; thanh ghi ngắn nhất |
| Hankel matrix; power sum; elementary symmetric polynomial | ma trận Hankel; tổng lũy thừa; đa thức đối xứng sơ cấp |
| generalized minimum distance decoding; reliability | giải mã khoảng cách tối thiểu tổng quát; độ tin cậy |
| report a failure; running example | báo thất bại; ví dụ xuyên suốt |

D5 Chapter 9 (Reed-Muller codes) chose these words. The registry gives mã Reed-Muller, phép dựng (u | u + v), giải mã theo đa số and mã Hadamard. The order of an RM code is bậc, and the order of a Hadamard matrix is cấp. Polar codes are mã cực.

| English | Vietnamese |
|---|---|
| reduced polynomial; total degree; subcube | đa thức rút gọn; bậc toàn phần; khối lập phương con |
| generalized Reed-Muller code; chain (of codes) | mã Reed-Muller tổng quát; dãy lồng nhau |
| vote; tie; pass (of an algorithm); layer | phiếu bầu; hòa phiếu; lượt duyệt; tầng |
| Sylvester's construction; complement (of a word) | phép dựng Sylvester; từ bù |
| fast transform; local decoding; polar codes | phép biến đổi nhanh; giải mã cục bộ; mã cực |
| ground station; spacecraft; transmitter | trạm mặt đất; tàu vũ trụ; máy phát |

D5 Chapter 10 (the MacWilliams identity) chose these words. The registry gives phân bố trọng số, đa thức trọng số, đặc trưng cộng tính của trường hữu hạn, đồng nhất thức MacWilliams, đa thức Krawtchouk, các mômen lũy thừa Pless, định lý Gleason về đa thức trọng số and cận quy hoạch tuyến tính. A weight enumerator is đa thức trọng số, the registry form, and the D5 front matter now says it too (it said đa thức đếm trọng số).

| English | Vietnamese |
|---|---|
| complete weight enumerator; joint weight enumerator | đa thức trọng số đầy đủ; đa thức trọng số đồng thời |
| MacWilliams transform; power moments; polynomials of Lloyd | phép biến đổi MacWilliams; các mômen lũy thừa; các đa thức của Lloyd |
| undetected error; extremal code | lỗi không bị phát hiện; mã cực trị |
| Mallows-Sloane bound; Molien formula; Bland rule | cận Mallows-Sloane; công thức Molien; quy tắc Bland |
| distance distribution; association scheme | phân bố khoảng cách; lược đồ kết hợp |
| semidefinite program; code over a ring | bài toán quy hoạch nửa xác định; mã trên vành |

D5 Chapter 11 (the Assmus-Mattson theorem) chose these words. The registry gives giá của một từ mã, t-thiết kế, hệ Steiner, bất đẳng thức Fisher, định lý Assmus-Mattson and thiết kế Witt. The Miracle Octad Generator keeps its English name.

| English | Vietnamese |
|---|---|
| design; block; point; k-subset | thiết kế; khối; điểm; tập con k phần tử |
| octad; dodecad | bộ tám; bộ mười hai |
| divisibility conditions; shortened dual | các điều kiện chia hết; mã đối ngẫu rút ngắn |
| treatment (of an experiment); Mathieu group | nghiệm thức; nhóm Mathieu |

D5 Chapter 12 (expander codes) chose these words. The chapter gives đồ thị Tanner, mã kiểm tra chẵn lẻ mật độ thấp, đồ thị giãn nở hai phía, láng giềng duy nhất, mã giãn nở and thuật toán lật bit. A check vertex is phép kiểm tra, and it is thỏa or không thỏa.

| English | Vietnamese |
|---|---|
| ready (position); queue; count; round; alternating rounds | sẵn sàng; hàng đợi; số đếm; vòng; các vòng luân phiên |
| parallel decoder; sequential algorithm; error pattern | bộ giải mã song song; thuật toán tuần tự; mẫu lỗi |
| expansion; loss (of a set); lossless expanders | độ giãn nở; độ hao hụt; đồ thị giãn nở không hao hụt |
| neighbours; greedy search; (c, d)-regular; density | láng giềng; tìm kiếm tham lam; (c, d)-chính quy; mật độ |
| Tanner code; code on the edges; Ramanujan graph | mã Tanner; mã trên các cạnh; đồ thị Ramanujan |
| all-ones vector; orthonormal eigenvectors; loops and double edges | vectơ toàn số 1; vectơ riêng trực chuẩn; khuyên và cạnh bội |
| soft decisions; belief propagation; spatially coupled code | quyết định mềm; lan truyền niềm tin; mã ghép nối không gian |
| memoryless symmetric channel; receiver; digital television | kênh nhị phân đối xứng không nhớ; máy thu; truyền hình số |

D5 Chapter 13 (list decoding) chose these words. The registry gives bán kính giải mã, giải mã danh sách, cận Johnson, dung lượng giải mã danh sách, bậc có trọng số, thuật toán Sudan, đạo hàm Hasse, bội tại một điểm and thuật toán Guruswami-Sudan. Named bounds say cận (cận Johnson, cận Elias-Bassalygo, cận Singleton). Bounded distance decoding stays giải mã khoảng cách giới hạn, as in Chapter 8, and a Hamming distance is not bold here. A radius is bán kính whether it counts errors or a fraction of errors, as the English does.

| English | Vietnamese |
|---|---|
| agreement; number of agreements; list size; Johnson radius | sự trùng khớp; số vị trí trùng khớp; kích thước danh sách; bán kính Johnson |
| unique decoding; unique decoding radius; exact radius; estimate | giải mã duy nhất; bán kính giải mã duy nhất; bán kính đúng; ước lượng |
| interpolation with multiplicity; double zero; zeros of high multiplicity | nội suy có bội; không điểm kép; các không điểm có bội cao |
| folding; folded code; folded Reed-Solomon code | phép gấp; mã gấp; mã Reed-Solomon gấp |
| root multiplicity; total degree; constant term; rank-nullity theorem | bội nghiệm; bậc toàn phần; hệ số tự do; định lý hạng và số khuyết |
| root finding; search for factors; node, leaf, branch (of the search tree) | tìm nghiệm; việc tìm các nhân tử; nút, lá, nhánh |
| soft information; list recovery; extractor; inner decoder | thông tin mềm; khôi phục danh sách; bộ trích xuất; bộ giải mã trong |
| algebraic geometry codes; checksum; constant word; logarithmic scale | mã hình học đại số; tổng kiểm tra; từ hằng; thang lôgarit |
| survey; preprint; milestone | bài tổng quan; bản thảo; cột mốc |

### 5.17 Partial differential equations (N9)

The N9 front matter chose these words. The registry has no N9 concepts yet; it gives phương trình truyền nhiệt, toán tử Laplace, hàm Green, tính chất giá trị trung bình, phân bố ôn hòa, hàm làm trơn and định lý divergence, and the front matter follows it. When the N9 chapters make some of the words below registry concepts, the registry term rules.

| English | Vietnamese |
|---|---|
| partial differential equation; model equation | phương trình đạo hàm riêng; phương trình mẫu |
| wave equation; Laplace equation | phương trình sóng; phương trình Laplace |
| elliptic, parabolic, hyperbolic | eliptic, parabolic, hyperbolic |
| characteristic curve; method of characteristics | đường cong đặc trưng (đường đặc trưng); phương pháp đường đặc trưng |
| maximum principle; energy method | nguyên lý cực đại; phương pháp năng lượng |
| heat kernel; fundamental solution | nhân nhiệt; nghiệm cơ bản |
| Poisson's formula; Kirchhoff's formula; Hopf-Lax formula | công thức Poisson; công thức Kirchhoff; công thức Hopf-Lax |
| Perron's method; Cauchy-Kovalevskaya theorem | phương pháp Perron; định lý Cauchy-Kovalevskaya |
| Weyl's law; Weyl's lemma | luật Weyl, as in N4; bổ đề Weyl |
| finite speed of propagation | tốc độ lan truyền hữu hạn |
| scalar conservation law; shock; entropy condition | luật bảo toàn vô hướng; sóng xung kích; điều kiện entropy |
| upwind scheme; Godunov's scheme; relaxation | lược đồ ngược gió; lược đồ Godunov; phương pháp giảm dư, as in C1 |
| balance law | định luật cân bằng |
| parabolic boundary; outward unit normal; half-space | biên parabolic; pháp tuyến đơn vị hướng ra ngoài; nửa không gian |
| spherical harmonics | hàm điều hòa cầu |
| Newtonian potential; viscosity solution; weak solution | thế vị Newton (registry); nghiệm nhớt; nghiệm yếu |
| well posed; ill-posed | đặt chỉnh (the registry term is bài toán đặt chỉnh); đặt không chỉnh, as in C1 |
| free boundary; traveling front | biên tự do; sóng lan truyền |
| Pitfall box; Link section | khung “Lỗi hay gặp”; mục “Liên kết”, as in the other volumes |
| closure (of a volume) | các cuốn sách mà cuốn sách này dựa vào, trực tiếp hay gián tiếp |
| Evolution Equations (N22) | Phương trình tiến hóa |

N9 Chapter 1 chose these words. The registry gives cấp của phương trình đạo hàm riêng, phương trình tựa tuyến tính, phương trình eliptic, phương trình parabolic, phương trình hyperbolic, ký hiệu chính, mặt đặc trưng, bài toán Cauchy, bài toán đặt chỉnh and định lý Cauchy-Kovalevskaya. Data of a problem are dữ kiện, and the N9 front matter now says dữ kiện too; affine is afin.

| English | Vietnamese |
|---|---|
| semilinear; fully nonlinear | nửa tuyến tính; phi tuyến hoàn toàn |
| type (elliptic, parabolic, hyperbolic) | loại |
| noncharacteristic surface; noncharacteristic data | mặt không đặc trưng; dữ kiện không đặc trưng |
| canonical form | dạng chính tắc, as in G4 |
| real analytic | giải tích thực |
| continuous dependence on the data | phụ thuộc liên tục vào dữ kiện |
| Hadamard's example; Tricomi equation | ví dụ Hadamard; phương trình Tricomi |

N9 Chapter 2 chose these words. The registry gives phương trình vận chuyển, đường cong đặc trưng, phương pháp đường đặc trưng, không đặc trưng, thảm họa gradient, số Courant and lược đồ ngược gió.

| English | Vietnamese |
|---|---|
| characteristic system; profile | hệ đặc trưng; biên dạng |
| breaking time; step data | thời điểm vỡ; dữ kiện bậc thang |
| generalized solution; in the integrated sense | nghiệm suy rộng; theo nghĩa tích phân |
| incompressible; rotation with shear | không nén được; phép quay có trượt |
| population with ages; life line; births | quần thể có cấu trúc tuổi; đường đời; lượt sinh |
| centered scheme; explicit centered scheme | lược đồ trung tâm; lược đồ hiện trung tâm |
| finite volumes; smear (a step) | phương pháp thể tích hữu hạn; làm nhòe |
| Courant-Friedrichs-Lewy condition | điều kiện Courant, Friedrichs và Lewy |

N9 Chapter 3 chose these words. The registry gives trung bình cầu, nguyên lý cực đại mạnh cho hàm điều hòa, bổ đề điểm biên của Hopf, bài toán Neumann cho phương trình Laplace, bổ đề Weyl cho toán tử Laplace, hàm điều hòa dưới and nâng điều hòa.

| English | Vietnamese |
|---|---|
| ball; ring (between two spheres); barrier | hình cầu, as in the registry (hình cầu mở, nhân Poisson của hình cầu) and N7, never quả cầu; vành khăn; hàm chắn |
| rigid motion; surface measure | phép dời hình; độ đo mặt |
| Harnack's principle; maximum norm | nguyên lý Harnack; chuẩn cực đại |
| five-point equations; sweep; residual; tolerance | các phương trình năm điểm; lượt quét; phần dư; ngưỡng sai số |
| discrete maximum principle; steady state | nguyên lý cực đại rời rạc; trạng thái dừng |
| homogeneous of degree k; point charge | thuần nhất bậc k; điện tích điểm |
| mollified copy; curves of equal value | bản làm trơn; các đường mức |

N9 Chapter 4 chose these words. The registry gives thế vị Newton, phương trình Poisson, hàm Green của toán tử Laplace, phương pháp ảnh, nhân Poisson của hình cầu, biến đổi Kelvin, phương pháp Perron and điểm biên chính quy. An electric potential is thế điện, as elsewhere in the audit.

| English | Vietnamese |
|---|---|
| Green's identities; representation formula | các đồng nhất thức Green; công thức biểu diễn |
| image charge; image point; (grounded) conductor | điện tích ảnh; điểm ảnh; vật dẫn (nối đất) |
| exterior ball; exterior cone; punctured ball | hình cầu ngoài; nón ngoài; hình cầu thủng |
| Perron solution; Lebesgue's spine; Wiener's criterion | nghiệm Perron; gai Lebesgue; tiêu chuẩn Wiener |
| capacity (of a set); exit point; generator (of a diffusion) | điện dung; điểm thoát; toán tử sinh |
| method of fundamental solutions; alternating method | phương pháp nghiệm cơ bản; phương pháp luân phiên |

N9 Chapter 5 (the heat equation) chose these words. The registry gives nghiệm tự đồng dạng, hình trụ không-thời gian, hiệu ứng làm trơn, tốc độ lan truyền vô hạn and ví dụ của Tychonoff. An implicit scheme is lược đồ ẩn, beside lược đồ hiện.

| English | Vietnamese |
|---|---|
| diffusivity; insulated end; damping length; yearly wave | hệ số khuếch tán; đầu mút cách nhiệt; độ dài tắt dần; sóng theo năm |
| equation of evolution; strong maximum principle; backward problem | phương trình tiến hóa; nguyên lý cực đại mạnh; bài toán ngược thời gian |
| variation of constants; error function; comparison function | biến thiên hằng số; hàm sai số; hàm so sánh |
| front (of the ink); hot layer; panels (of a quadrature) | mép trước; lớp nóng; đoạn con |
| multi-index; locally uniformly; monotone convergence | đa chỉ số; đều địa phương; hội tụ đơn điệu |
| Gaussian integral; ratio test; Weierstrass test; Cauchy's estimates | tích phân Gauss; tiêu chuẩn tỉ số; tiêu chuẩn Weierstrass; các ước lượng Cauchy |
| independent increments | số gia độc lập |

N9 Chapter 6 (the wave equation) chose these words. The registry gives công thức d'Alembert, miền phụ thuộc, miền ảnh hưởng, công thức Kirchhoff, phương pháp hạ chiều, công thức Poisson cho phương trình sóng, nguyên lý Huygens and thế trễ.

| English | Vietnamese |
|---|---|
| leapfrog scheme; plucked string; standing wave; plane wave | lược đồ nhảy cóc; dây được gảy; sóng dừng; sóng phẳng |
| parallelogram rule; method of reflection; free end | quy tắc hình bình hành; phương pháp phản xạ; đầu tự do |
| equation of Euler, Poisson and Darboux; focus; loss of one derivative | phương trình Euler, Poisson và Darboux; tiêu điểm; mất một đạo hàm |
| telegraph equation; balanced cable; echo; pitch; tone color | phương trình điện báo; cáp cân bằng; tiếng vọng; cao độ; âm sắc |
| cylindrical wave; spherical wave; light ray; area element | sóng trụ; sóng cầu; tia sáng; phần tử diện tích |

N9 Chapter 7 (separation of variables and eigenfunctions) chose these words. The registry gives phương pháp tách biến, trị riêng Dirichlet, tập nút, hàm điều hòa cầu, không gian năng lượng, bất đẳng thức Poincaré với giá trị biên bằng không, tính đơn điệu theo miền and luật Weyl. A Dirichlet eigenvalue is trị riêng Dirichlet, and the registry now says so too. A trial function (of the min-max principle) is hàm thử nghiệm, apart from a test function, hàm thử; Chapter 8 follows this.

| English | Vietnamese |
|---|---|
| product solution; nodal line; mode; lattice point | nghiệm dạng tích; đường nút; dạng dao động; điểm nguyên |
| trial function; trial space | hàm thử nghiệm; không gian thử nghiệm |
| Fejér means; corner conditions; Laplace's series; addition theorem | trung bình Fejér; điều kiện góc; chuỗi Laplace; định lý cộng |
| inverse iteration; conjugate gradients; five-point matrix | phép lặp nghịch đảo; phương pháp gradient liên hợp; ma trận năm điểm |
| L-shaped region; re-entrant corner; isospectral | miền hình chữ L; góc lõm; đẳng phổ |
| Weyl's inequality; orthogonal complement; square integrable | bất đẳng thức Weyl; phần bù trực giao; bình phương khả tích |

N9 Chapter 8 (energy methods) chose these words. The registry gives phương pháp năng lượng, tích phân Dirichlet, nguyên lý Dirichlet cho phương trình Laplace, năng lượng của sóng, tốc độ lan truyền hữu hạn, tính duy nhất ngược thời gian, sự chia đều năng lượng and lược đồ Crank-Nicolson. A backward cone is nón ngược thời gian, as the backward problem of Chapter 5 is bài toán ngược thời gian.

| English | Vietnamese |
|---|---|
| kinetic energy; potential energy; elastic energy | động năng; thế năng; năng lượng đàn hồi |
| damped wave; damping (coefficient); critical damping; damper | sóng tắt dần; hệ số tắt dần; tắt dần tới hạn; bộ giảm chấn |
| decay rate; energy flow; heat flow; heat content; heat conductivity | tốc độ suy giảm; dòng năng lượng; dòng nhiệt; nhiệt lượng; hệ số dẫn nhiệt |
| insulated walls; cold walls; corner (of a plucked string) | thành cách nhiệt; thành lạnh; điểm gãy |
| in the mean; classical solution; problem of evolution | theo trung bình bình phương; nghiệm cổ điển; bài toán tiến hóa |
| Caccioppoli's inequality; Robin condition; characteristic triangle; half step | bất đẳng thức Caccioppoli; điều kiện Robin; tam giác đặc trưng; nửa bước |

N9 Chapter 9 (the Hamilton-Jacobi equation) chose these words. The registry gives bài toán Cauchy cho phương trình Hamilton-Jacobi, dải đặc trưng, bao hình của nghiệm, phương trình eikonal, công thức Hopf-Lax and hàm nửa lõm. A Lagrangian stays Lagrangian, as in the N9 front matter; a Hamiltonian is hàm Hamilton, and a shock is sóng xung kích. A memoir (of Hamilton, of Clairaut) is công trình.

| English | Vietnamese |
|---|---|
| superlinear; semiconcave; semiconcavity | siêu tuyến tính; nửa lõm; tính nửa lõm |
| focal point; focal curve; osculating circle; signed curvature | tiêu điểm; đường tiêu; đường tròn mật tiếp; độ cong có dấu |
| zigzag function; wedge; lower envelope; fire front | hàm răng cưa; hình nêm; bao dưới; mặt lửa |
| corner that points up; corner that points down | điểm gãy hướng lên; điểm gãy hướng xuống |
| fast sweeping; Hopf-Lax solution | phương pháp quét nhanh; nghiệm Hopf-Lax |
| Snell's law of refraction; Young's inequality; Rademacher's theorem | định luật khúc xạ Snell; bất đẳng thức Young; định lý Rademacher |

N9 Chapter 10 (conservation laws) chose these words. The registry gives luật bảo toàn vô hướng, phương trình Burgers, nghiệm tích phân, điều kiện Rankine-Hugoniot, sóng loãng, điều kiện entropy, sóng xung kích, nghiệm entropy, công thức Lax-Oleinik, bài toán Riemann, phép biến đổi Cole-Hopf and lược đồ Godunov. A flux is thông lượng and the data are dữ kiện, as in the earlier N9 chapters; a transport equation is phương trình vận chuyển, as in the registry.

| English | Vietnamese |
|---|---|
| weak solution; jump; fan; breaking time | nghiệm yếu; bước nhảy; quạt; thời điểm vỡ |
| strictly convex; uniformly convex; strictly concave | lồi ngặt; lồi đều; lõm ngặt |
| contraction theorem; doubling variables; one-sided bound | định lý co; nhân đôi biến; cận một phía |
| viscosity; vanishing viscosity; traveling wave; N-wave | độ nhớt; độ nhớt triệt tiêu; sóng chạy; sóng N |
| conservative scheme; monotone scheme; cell; chord | lược đồ bảo toàn; lược đồ đơn điệu; ô; dây cung |
| traffic flow; traffic light; queue; density | dòng giao thông; đèn giao thông; hàng xe; mật độ |
| gas dynamics; momentum | động lực học chất khí; động lượng |

N9 Chapter 11 (the Fourier transform method and fundamental solutions) chose these words. The registry gives nghiệm cơ bản tiến, phương trình Helmholtz, điều kiện bức xạ Sommerfeld, định lý Malgrange-Ehrenpreis, toán tử hypoelliptic, hệ thức tán sắc and phương trình Klein-Gordon. A parametrix stays parametrix. The dual variables of the transform are biến đối ngẫu.

| English | Vietnamese |
|---|---|
| symbol (of an operator); transpose; reflected distribution; total mass | ký hiệu; chuyển vị; phân bố phản xạ; khối lượng toàn phần |
| flash (of heat); wave kernel; solid cone | chớp nhiệt; nhân sóng; nón đặc |
| forward solution; backward solution | nghiệm tiến; nghiệm lùi |
| outgoing wave; incoming wave; outgoing solution | sóng đi ra; sóng đi vào; nghiệm đi ra |
| wave number; wave vector; wave length; crest | số sóng; vectơ sóng; bước sóng; đỉnh sóng |
| phase speed; group velocity; dispersion | tốc độ pha; vận tốc nhóm; sự tán sắc |
| periodic solver; copies (by a period) | chương trình giải tuần hoàn; bản tịnh tiến |

### 5.18 Algebraic geometry (G7)

G7 Chapters 1 to 7 chose these words. The volume writes afin, as P3 Chapter 8 does.

| English | Vietnamese |
|---|---|
| affine variety; affine space; affine piece | đa tạp afin; không gian afin; mảnh afin |
| Nullstellensatz | Nullstellensatz in running text; định lý không điểm in links, as in A7 |
| node; cusp; nodal cubic; cuspidal cubic | điểm nút; điểm lùi; đường bậc ba có điểm nút; đường bậc ba có điểm lùi |
| zero set; common zero; vanish on a set | tập không điểm; không điểm chung; triệt tiêu trên một tập |
| the dictionary (points and ideals) | từ điển |
| component; hypersurface | thành phần; siêu mặt |
| polynomial map; pullback | ánh xạ đa thức; kéo lùi của hàm, and phép kéo lùi for the map |
| dominant | trội |
| isomorphism onto a closed subvariety | đẳng cấu lên một đa tạp con đóng |
| principal open set | tập mở chính |
| finer topology; diagonal; graph (of a map) | tôpô mịn hơn; đường chéo; đồ thị |
| cofinite topology | tôpô đối hữu hạn |
| special linear group; general linear group | nhóm tuyến tính đặc biệt; nhóm tuyến tính tổng quát |
| resultant; Sylvester matrix; leading coefficient | kết thức; ma trận Sylvester; hệ số cao nhất |
| idempotent; nilpotent element; reduced ring | phần tử lũy đẳng; phần tử lũy linh; vành rút gọn |
| cyclic matrix; Jordan block | ma trận cyclic, as vectơ cyclic; khối Jordan |
| weight (of a monomial) | trọng số |
| Eisenstein's criterion; Chinese remainder theorem | tiêu chuẩn Eisenstein; định lý phần dư Trung Hoa |
| form (homogeneous polynomial); homogeneous part; homogeneous ideal | dạng; phần thuần nhất; iđêan thuần nhất |
| standard affine piece; point, line and hyperplane at infinity | mảnh afin chuẩn; điểm, đường thẳng và siêu phẳng ở vô cực |
| affine cone over X; cone (surface) | nón afin trên X; mặt nón |
| skew lines | các đường thẳng chéo nhau |
| homogenize; dehomogenize; projective closure | thuần nhất hóa; khử thuần nhất hóa; bao đóng xạ ảnh |
| projective map; projectively equivalent | ánh xạ xạ ảnh; tương đương xạ ảnh |
| quadric; vertex; double line; twisted cubic | mặt bậc hai; đỉnh; đường thẳng kép; đường bậc ba xoắn |
| points in general linear position | các điểm ở vị trí tổng quát tuyến tính |
| rational normal curve; division ring; Fano plane | đường cong hữu tỉ chuẩn tắc; vành chia; mặt phẳng Fano |
| quasi-projective variety; complete variety | đa tạp tựa xạ ảnh; đa tạp đầy đủ |
| regular function; morphism; inclusion or embedding | hàm chính quy; cấu xạ; phép nhúng |
| punctured plane | mặt phẳng bỏ đi gốc tọa độ |
| Segre and Veronese embedding; bihomogeneous | phép nhúng Segre, phép nhúng Veronese; song thuần nhất |
| hyperplane section; binary form | thiết diện siêu phẳng; dạng hai biến |
| rational map; rational function; domain (of a rational map) | ánh xạ hữu tỉ; hàm hữu tỉ; miền xác định |
| birational; rational variety; unirational | song hữu tỉ; đa tạp hữu tỉ; đơn hữu tỉ |
| function field; purely transcendental extension | trường hàm; mở rộng siêu việt thuần túy |
| quadratic Cremona transformation; corner (of its triangle) | phép biến đổi Cremona bậc hai; đỉnh |
| Fermat's descent; pencil; gluing | phép xuống thang; chùm; dán lại |
| cubic hypersurface; smooth | siêu mặt bậc ba; trơn |
| proper (morphism); spectrum (of a ring) | riêng; phổ |
| dimension of a variety; pure dimension; codimension | số chiều của đa tạp; số chiều thuần; đối chiều |
| chain; maximal chain | xích; xích tối đại |
| chain; maximal chain; maximal ideal | xích; xích tối đại; iđêan tối đại |
| finite morphism; with finite fibres | cấu xạ hữu hạn; "có các thớ hữu hạn" |
| projection from a point | phép chiếu từ một điểm |
| fibre; theorem on the dimension of fibres; general fibre | thớ; định lý về số chiều của thớ; thớ tổng quát |
| constructible set; determinantal variety; incidence variety | tập xây dựng được; đa tạp định thức; đa tạp liên thuộc |
| complete intersection; set-theoretic complete intersection | giao đầy đủ; giao đầy đủ theo nghĩa tập hợp |
| separating transcendence basis; perfect field | cơ sở siêu việt tách; trường hoàn chỉnh |
| lying over; height (of a prime) | tính nằm trên; độ cao |
| strictly upper triangular; leading coefficient; monic | tam giác trên ngặt; hệ số cao nhất; monic |
| tangent space; projective tangent space; linear part | không gian tiếp xúc; không gian tiếp xúc xạ ảnh; phần tuyến tính |
| order (of a zero, a function, a power series); order of contact | cấp; cấp tiếp xúc. The word bậc is only for the degree |
| smooth point; singular point; singular locus | điểm trơn; điểm kỳ dị (with y); tập các điểm kỳ dị |
| derivation at p; differential; local parameters | phép đạo hàm tại p; vi phân; các tham số địa phương |
| to meet transversally; transversal intersection | cắt nhau hoành; giao hoành |
| dual projective space; dual variety; biduality | không gian xạ ảnh đối ngẫu; đa tạp đối ngẫu; song đối ngẫu |
| generic smoothness; resolution of singularities | tính trơn tổng quát; giải kỳ dị |
| multiplicity; simple, double, triple, fourfold point | bội; điểm đơn, điểm kép, điểm bội ba, điểm bội bốn |
| ordinary multiple point; tacnode; branch; lowest part | điểm bội thường; điểm tự tiếp xúc; nhánh; phần thấp nhất |
| formal equivalence; formal change of coordinates | tương đương hình thức; phép đổi tọa độ hình thức |
| completing the square; normal form | bổ sung thành bình phương; dạng chuẩn |
| flex; bitangent; Hessian curve | điểm uốn; tiếp tuyến kép; đường cong Hesse |
| discrete valuation ring; uniformizer | vành định giá rời rạc; phần tử đơn trị hóa |
| linear system; pencil; base point | hệ tuyến tính; chùm; điểm cơ sở |
| affine part | phần afin |
| intersection number; multiplicity of a component | số giao; bội của một thành phần |
| degree of a projective variety; Hilbert polynomial | bậc của đa tạp xạ ảnh; đa thức Hilbert |
| homogeneous coordinate ring; exact sequence; onto | vành tọa độ thuần nhất; dãy khớp; toàn ánh |
| quartic; quintic; repeated factor; leading term | đường bậc bốn; đường bậc năm; nhân tử bội; hạng tử cao nhất |
| resultant with respect to y; to kill a module | kết thức theo y; linh hóa một môđun |
| general linear section; general plane | thiết diện tuyến tính tổng quát; mặt phẳng tổng quát |
| Veronese surface; Segre variety; dual curve | mặt Veronese; đa tạp Segre; đường cong đối ngẫu |
| Pascal's theorem; Cayley-Bacharach theorem | định lý Pascal; định lý Cayley-Bacharach |

G7 Chapter 8 added these words.

| English | Vietnamese |
|---|---|
| divisor; effective; principal; canonical divisor | ước; ước hữu hiệu; ước chính; ước chính tắc |
| linear equivalence; divisor class group | tương đương tuyến tính; nhóm lớp ước |
| zero; simple, double zero; pole; order at a point | không điểm; không điểm đơn, kép; cực điểm; cấp tại một điểm |
| genus; Riemann-Roch space; complete linear system | giống; không gian Riemann-Roch; hệ tuyến tính đầy đủ |
| line section | thiết diện đường thẳng |
| polar part; partial fraction decomposition | phần chính, as in G6; phép phân tích thành phân thức đơn giản |
| repartition; entry of a repartition; adele | phân bố (trên đường cong); thành phần; adele |
| index of speciality; special divisor; defect; obstruction | chỉ số đặc biệt; ước đặc biệt; độ hụt; vật cản |
| residue; residue pairing; holomorphic differential | thặng dư; phép ghép cặp thặng dư; vi phân chỉnh hình |
| ramification index; ramification point; branch point | chỉ số phân nhánh; điểm phân nhánh; điểm rẽ nhánh |
| double covering; Hurwitz formula; handle | phủ hai lá; công thức Hurwitz; quai |
| smooth projective model; canonical curve | mô hình xạ ảnh trơn; đường cong chính tắc |
| to separate points, directions | tách các điểm, tách các phương |
| gap; Clifford's bound | khoảng trống; cận Clifford |
| stable subspace; finite rank; commutator (Tate's proof) | không gian con ổn định; hạng hữu hạn; hoán tử |

G7 Chapter 9 added these words.

| English | Vietnamese |
|---|---|
| blow-up; to blow up; blown-up plane | phép nổ; nổ (một điểm); mặt phẳng được nổ |
| exceptional curve, set; direction (a point of $E$) | đường cong, tập ngoại lệ; hướng |
| total transform; strict transform | biến đổi toàn phần; biến đổi ngặt |
| tangent cone; Möbius band | nón tiếp xúc; dải Möbius |
| resolution of singularities; infinitely near point | phép giải kỳ dị; điểm vô cùng gần |
| total ring of fractions; zero ring | vành thương toàn phần; vành không |
| geometric genus; self-intersection number | giống hình học; số tự giao |
| class of a curve on a blown-up plane | lớp của một đường cong trên mặt phẳng được nổ |
| to contract; contraction | co (thành một điểm); phép co |
| chain; diagram, dot, edge | xích; sơ đồ, chấm, cạnh |
| conditions of adjunction (of adjoint curves and surfaces) | các điều kiện phụ hợp |

G7 Chapter 10 added these words.

| English | Vietnamese |
|---|---|
| Grassmannian; Grassmannian variety (the concept) | đa tạp Grassmann; đa tạp đại số Grassmann |
| Plücker coordinates, relation, embedding | tọa độ Plücker, hệ thức Plücker, phép nhúng Plücker |
| wedge product; decomposable; Klein quadric | tích ngoài; khả phân; mặt bậc hai Klein |
| transversal (a line that meets the given lines) | đường cắt chung; the word hoành is only for transversal intersection |
| full flag; flag variety; chain of subspaces | cờ đầy đủ; đa tạp cờ; xích các không gian con |
| chart; pivot; row space | bản đồ; phần tử trụ; không gian hàng |
| (reduced) echelon matrix; jump | ma trận bậc thang (rút gọn); bước nhảy |
| Schubert cell, variety, calculus; class of a point | ô, đa tạp, phép tính Schubert; lớp của một điểm |
| expected dimension; general translates | số chiều kỳ vọng; các tịnh tiến tổng quát |
| eigenline; golden ratio | đường thẳng riêng; tỉ số vàng |
| share (of cases); total positivity | tỉ lệ; tính dương toàn phần |
| stated (without proof) | chỉ phát biểu |

G7 Chapter 11 added these words.

| English | Vietnamese |
|---|---|
| cubic surface; Clebsch diagonal surface; surface of Cayley | mặt bậc ba; mặt chéo Clebsch; mặt Cayley |
| plane section; residual conic; multiple factor | thiết diện phẳng; đường conic còn lại; nhân tử bội |
| tritangent plane; Eckardt point; flex tangent | mặt phẳng tiếp xúc tại ba điểm; điểm Eckardt; tiếp tuyến uốn |
| skew lines; real line | đường thẳng chéo nhau; đường thẳng thực |
| six points in general position for cubics | sáu điểm ở vị trí tổng quát đối với đường bậc ba |
| six; ordered six; double-six | bộ sáu; bộ sáu có thứ tự; bộ sáu kép |
| configuration; pairing (of the four variables) | cấu hình; cách ghép |
| monodromy group | nhóm đơn đạo |

G7 Chapter 12 added these words.

| English | Vietnamese |
|---|---|
| space with functions; prevariety; abstract variety | không gian với các hàm; tiền đa tạp; đa tạp trừu tượng |
| separated; complete variety | tách; đa tạp đầy đủ |
| gluing; gluing data; page; overlap | phép dán; dữ liệu dán; trang; phần giao |
| line with two origins; plane with two origins | đường thẳng có hai gốc; mặt phẳng có hai gốc |
| normal variety; normalization | đa tạp chuẩn tắc; phép chuẩn hóa |
| Whitney's umbrella | chiếc ô Whitney |
| ring of invariants; quotient by a finite group | vành các bất biến; thương theo một nhóm hữu hạn |
| line bundle; section; transition function; trivial | phân thớ đường; lát cắt; hàm chuyển; tầm thường |
| local equation (of a divisor) | phương trình địa phương |

### 5.19 Algebraic number theory (T2)

T2 chose these words.

| English | Vietnamese |
|---|---|
| number field; ring of integers; integral basis | trường số; vành các số nguyên; cơ sở nguyên |
| embedding; signature; norm; trace | phép nhúng; ký số; chuẩn; vết |
| discriminant; different; conductor | biệt thức; iđêan sai phân; dẫn tử |
| ideal class group; class number | nhóm lớp iđêan; số lớp |
| ramified; totally ramified; inert; splits | phân nhánh; phân nhánh hoàn toàn; trơ; phân rã |
| residue degree | bậc thặng dư |
| lattice; covolume; Minkowski bound | dàn; đối thể tích; cận Minkowski |
| reduced form; genus | dạng rút gọn; giống |
| root of unity; character | căn của đơn vị; đặc trưng |
| valuation; place; completion | định giá; chỗ của một trường số; bổ sung đầy đủ |
| local-global principle | nguyên lý địa phương-toàn cục |
| finiteness of the class group; relation matrix | tính hữu hạn của nhóm lớp; ma trận quan hệ |
| S-integer; S-unit; S-unit equation | số S-nguyên; phần tử S-khả nghịch; phương trình phần tử S-khả nghịch |
| unit theorem; unit rank; unit lattice | định lý về các phần tử khả nghịch; hạng của nhóm các phần tử khả nghịch; dàn các phần tử khả nghịch |
| fundamental unit; system of fundamental units; regulator | phần tử khả nghịch cơ bản; hệ phần tử khả nghịch cơ bản; số điều chỉnh |
| logarithmic embedding; CM field; real subfield | phép nhúng lôgarit; trường CM; trường con thực |
| Artin's bound; norm equation; descent | cận Artin; phương trình chuẩn; phép xuống thang |
| squarefree; cube-free | không có ước chính phương; không có ước lập phương |
| Dirichlet series; Euler product; summation by parts | chuỗi Dirichlet; tích Euler; phép lấy tổng từng phần |
| simple pole; residue; to continue (a function) | cực điểm đơn; thặng dư; thác triển |
| lattice point; Lipschitz boundary; tame boundary | điểm dàn; biên Lipschitz; biên hiền |
| Dedekind zeta function; completed zeta function | hàm zeta Dedekind; hàm zeta đầy đủ |
| analytic class number formula; functional equation | công thức giải tích cho số lớp; phương trình hàm |
| primitive character; character modulo m | đặc trưng nguyên thủy; đặc trưng modulo m |
| quadratic residue; non-residue | thặng dư bậc hai; phi thặng dư bậc hai |
| Dirichlet density; natural density | mật độ Dirichlet; mật độ tự nhiên |
| composite (of two fields) | trường hợp thành |
| leading coefficient (of an expansion at a point) | hệ số dẫn đầu; of a polynomial: hệ số cao nhất |

### 5.20 Signal processing (C6)

C6 Chapters 6 to 10 chose these words. "Bound" is cận, "bounded" is bị chặn, and noise is always nhiễu. The registry gives the terms with an entry of their own.

| English | Vietnamese |
|---|---|
| gain; decibel; delay; impulse response; frequency response | độ lợi; đêxiben; độ trễ; đáp ứng xung; đáp ứng tần số |
| tone; click; whistle; beats; envelope | âm thuần; tiếng tách; tiếng huýt sáo; phách; đường bao |
| window; hop; overlap-add; Hann window; sine window | cửa sổ; bước dịch; cộng chồng; cửa sổ Hann; cửa sổ sin |
| ridge (of a chirp); cross term; marginals | đường gờ; số hạng chéo; phân phối biên |
| frame; bounds of a frame; frame operator; analysis map | khung; các cận của khung; toán tử khung; ánh xạ phân tích |
| phase retrieval; sound coder | bài toán khôi phục pha; bộ mã hóa âm thanh |
| scaling function; details; lifting step; cascade algorithm | hàm tỉ lệ; chi tiết; bước nâng; thuật toán tầng |
| low-pass filter; high-pass filter; perfect reconstruction | bộ lọc thông thấp; bộ lọc thông cao; tái tạo hoàn hảo |
| tap (of a filter); vanishing moments | hệ số của bộ lọc; mômen triệt tiêu |
| pixel; picture; image; mask; edge detection | điểm ảnh; bức ảnh; ảnh; mặt nạ; phát hiện cạnh |
| blur; deconvolution; matched filter | làm nhòe; giải chập; bộ lọc phối hợp |
| nonzero entry of a vector; nonzero entry of a matrix; support | thành phần khác không; phần tử khác không; giá |
| sparse; k-sparse; dictionary; atom; coherence; spark | thưa; k-thưa; từ điển; nguyên tử; độ kết hợp; spark |
| soft thresholding; hard thresholding; greedy method | ngưỡng mềm; ngưỡng cứng; phương pháp tham lam |
| basis pursuit; orthogonal matching pursuit; recovery | theo đuổi cơ sở; theo đuổi khớp trực giao; khôi phục |
| oracle; risk; residual; union bound | nhà tiên tri (oracle); rủi ro; phần dư; cận hợp |
| compressed sensing; measurement matrix; dual certificate | lấy mẫu nén; ma trận đo; chứng chỉ đối ngẫu |
| null space property; restricted isometry constant | tính chất không gian null; hằng số đẳng cự hạn chế |

C6 Chapters 1 to 5 chose these words.

| English | Vietnamese |
|---|---|
| sample; sampling rate; oversampling; downsampling; upsampling | mẫu; tốc độ lấy mẫu; lấy mẫu vượt mức; giảm mẫu; tăng mẫu |
| folding; folding frequency; aliasing; an alias | gấp; tần số gấp; chồng phổ; bí danh |
| zero-order hold; second-order section | khâu giữ bậc không; khâu bậc hai |
| quantizer; quantization error; dither | bộ lượng tử hóa; sai số lượng tử hóa; nhiễu rung |
| frequency bin; spectral leakage; periodogram | ngăn tần số; rò rỉ phổ; chu kỳ đồ |
| overlap-add method (a long convolution in blocks) | phương pháp cộng chồng |
| passband; stopband; transition band; ripple | dải thông; dải chắn; dải chuyển tiếp; gợn sóng |
| attenuation; cutoff; linear phase; equiripple | độ suy giảm; tần số cắt; pha tuyến tính; gợn sóng đều |
| exchange method; level (of the error) | phương pháp trao đổi; mức |
| wide-sense stationary; power spectral density | dừng theo nghĩa rộng; mật độ phổ công suất |
| echo canceling; step (of a learning filter) | khử tiếng vọng; bước |
| transfer function; region of convergence; minimum phase | hàm truyền; miền hội tụ; pha tối thiểu |
| resonator; notch filter; all-pass filter | bộ cộng hưởng; bộ lọc chặn dải hẹp; bộ lọc toàn thông |

### 5.21 One word in all volumes (#826)

The coordinator chose one word for each of these concepts in #826, and the pages, figures and registry of all volumes now use it. A new page uses it too.

| English | Vietnamese |
|---|---|
| ramified (prime, point), ramification index | phân nhánh, chỉ số phân nhánh; rẽ nhánh stays for a branch point, a branched covering and a bifurcation |
| inert prime | trơ; nhóm quán tính stays for the inertia group |
| presentation (of a group or a module) | trình bày; biểu diễn is a representation |
| clause of a definition or of a recursion | mục (mục 3 của định nghĩa); a clause of a CNF is mệnh đề tuyển, and mệnh đề alone is a statement or a proposition |
| lattice (a discrete subgroup) | dàn, the word for a lattice order too; lưới is a grid, a net, a lattice path or a plane lattice of G2 |
| preimage | nghịch ảnh |
| evaluation, evaluation map | phép lấy giá trị, ánh xạ lấy giá trị; định giá is a valuation |
| error evaluator polynomial | đa thức tính giá trị lỗi |
| normalization by evaluation | chuẩn hóa bằng tính giá trị |
| isolated, removable, essential singularity | điểm kỳ dị cô lập, bỏ được, cốt yếu |
| point, line at infinity | điểm ở vô cực, đường thẳng ở vô cực; a limit may say dần tới vô cùng or dần tới vô cực |
| logarithm | lôgarit; lôga chuẩn and lõm loga stay |
| likelihood ratio | tỉ số hợp lý |
| completion | bổ sung đầy đủ for a metric space or a field with an absolute value; đầy đủ hóa for the $I$-adic completion and in category theory |
| leading term of a polynomial | hạng tử cao nhất; số hạng dẫn đầu stays for an asymptotic expansion |
| constant term of a polynomial | hạng tử tự do; the constant term of a series may be số hạng |
| certificate | chứng chỉ; the verb certify stays chứng nhận |
| extensionality, axiom of extensionality | tính ngoại diên, tiên đề ngoại diên; mở rộng is an extension |
| maximal atlas | tập bản đồ tối đại; a maximal solution of an ODE stays nghiệm cực đại |
| squarefree integer | không có ước chính phương (a definition adds lớn hơn 1) |
| squarefree polynomial or ideal | không có nhân tử bình phương |
| strict, strictly | ngặt; chặt is tight or sharp |
| clause (of SAT) | mệnh đề tuyển |
| derangement | hoán vị không điểm bất động |

These concepts keep two words, because the meanings differ:

| English | Vietnamese |
|---|---|
| kernel | hạt nhân (of a map), nhân (of an integral: Poisson, heat, Dirichlet), hạch (a Markov kernel, a kernel of machine learning, the kernel of a density estimate) |
| separable | khả li (a space), tách được (a field extension, a polynomial) |
| module | môđun (algebra, and the modulus of a number), mô-đun (a module of software, as in Lean) |
| fixed point | điểm bất động; điểm cố định only for a point that is held in place |
| homogeneous | thuần nhất; đẳng cấp for the type of an ODE in N4 |
| pullback | kéo lùi (of a form or a function), tích thớ (in a category) |
| order | cấp (of a zero, a pole, a group), bậc is a degree |

These concepts have two words in older pages, and those pages do not change. A new page uses the first word:

| English | Vietnamese |
|---|---|
| open ball, closed ball | hình cầu mở, hình cầu đóng; also quả cầu |
| identity (an equation) | đồng nhất thức in the volumes for university, hằng đẳng thức in the school volumes; đẳng thức in a fixed name, as đẳng thức Parseval |
| completing the square | hoàn thành bình phương; also đưa về bình phương đủ, bổ sung thành bình phương |
| tolerance | dung sai; also ngưỡng sai số |
| outlier | giá trị ngoại lai, and điểm ngoại lai for a point of a data set |
| lattice point | điểm dàn for a point of a dàn, as $\mathbb{Z}[i]$; điểm lưới for a point of $\mathbb{Z}^2$ in T1 and of a grid |

### 5.22 Elliptic equations (N11)

N11 fixed these words from its plan, before its chapters. The words of N7, N8 and N9 stay: đạo hàm yếu, nghiệm yếu, bất đẳng thức Caccioppoli, lược đồ đơn điệu, hàm thử, bản làm trơn. When a chapter makes a word a registry concept, the registry term rules. Extension of a function or of a class outside its set is thác triển, as in N7 and N9 (thác triển bằng $0$); mở rộng is an extension of fields, groups or modules.

| English | Vietnamese |
|---|---|
| extension operator; trace operator; boundary trace | toán tử thác triển; toán tử vết; vết trên biên |
| Lipschitz domain; bi-Lipschitz map; uniformly convex domain | miền Lipschitz; ánh xạ song Lipschitz; miền lồi đều |
| Sobolev exponent; embedding; Riesz potential | số mũ Sobolev; phép nhúng; thế vị Riesz |
| X inequality (Morrey, Poincaré-Wirtinger, Korn, Gårding, ...) | bất đẳng thức X, with no của |
| uniformly elliptic; elliptic system | eliptic đều; hệ eliptic |
| divergence form; nondivergence form | dạng divergence; dạng không divergence, as định lý divergence; phân kỳ stays for series |
| negative Sobolev space; dual space | không gian Sobolev cấp âm; không gian đối ngẫu |
| transmission condition; natural boundary condition | điều kiện truyền qua; điều kiện biên tự nhiên |
| finite element method; biharmonic equation | phương pháp phần tử hữu hạn; phương trình song điều hòa |
| strong solution; classical solution; stable solution; ground state solution | nghiệm mạnh; nghiệm cổ điển; nghiệm ổn định; nghiệm trạng thái cơ bản |
| subsolution; supersolution; comparison principle | nghiệm dưới; nghiệm trên; nguyên lý so sánh |
| maximum principle for elliptic operators | nguyên lý cực đại cho toán tử eliptic |
| regularity; interior regularity; boundary regularity; partial regularity | tính chính quy; tính chính quy bên trong; tính chính quy tới biên; tính chính quy từng phần |
| difference quotient method; Aubin-Nitsche duality | phương pháp tỉ sai phân; đối ngẫu Aubin-Nitsche |
| singular set; corner singularity | tập kỳ dị; kỳ dị tại góc |
| method of moving planes; Bernstein's gradient method; monotone iteration | phương pháp mặt phẳng di động; phương pháp gradient Bernstein; phép lặp đơn điệu |
| Hölder space; Campanato's characterization | không gian Hölder; cách đặc trưng Campanato |
| a priori estimate; Schauder estimate | ước lượng tiên nghiệm; ước lượng Schauder |
| freezing the coefficients; method of continuity; bootstrapping | đóng băng hệ số; phương pháp liên tục; lập luận bootstrap (at the first use explained as nâng dần tính chính quy) |
| stopping cubes; dyadic cube | các hình lập phương dừng; hình lập phương nhị phân |
| reverse Hölder inequality; weak Harnack inequality | bất đẳng thức Hölder ngược; bất đẳng thức Harnack yếu |
| principal eigenvalue; Neumann eigenvalue; nodal domain | trị riêng chính; trị riêng Neumann; miền nút, as tập nút in N9 |
| Hadamard's variation formula; Pohozaev identity | công thức biến phân Hadamard; đồng nhất thức Pohozaev |
| De Giorgi iteration; Moser iteration; decay of oscillation | phép lặp De Giorgi; phép lặp Moser; sự giảm dao độ |
| homogenized coefficient; periodic homogenization | hệ số thuần nhất hóa; thuần nhất hóa tuần hoàn |
| upper contact set; measure estimate | tập tiếp xúc trên; ước lượng độ đo |
| quasilinear, fully nonlinear elliptic equation | phương trình eliptic tựa tuyến tính, phi tuyến hoàn toàn |
| bounded slope condition; boundary gradient estimate | điều kiện độ dốc bị chặn; ước lượng gradient tại biên |
| linear elasticity; strain; stress | đàn hồi tuyến tính; biến dạng; ứng suất |

### 5.23 Analytic number theory (T3)

T3 fixed these words from its plan, before its chapters. The words of T1, T2 and N5 stay: hàm số học, tổng Gauss, chuỗi Dirichlet, phép lấy tổng từng phần, mật độ Dirichlet, không điểm of a function (nghiệm of an equation), acgumen. When a chapter makes a word a registry concept, the registry term rules.

| English | Vietnamese |
|---|---|
| partial summation | phép lấy tổng từng phần |
| abscissa of (absolute) convergence | hoành độ hội tụ (tuyệt đối) |
| mean value of an arithmetic function | giá trị trung bình của hàm số học |
| Dirichlet divisor problem; Gauss circle problem; Titchmarsh divisor problem | bài toán ước số Dirichlet; bài toán đường tròn Gauss; bài toán ước số Titchmarsh |
| critical strip; critical line | dải tới hạn; đường tới hạn |
| trivial zero; nontrivial zero; exceptional zero | không điểm tầm thường; không điểm không tầm thường; không điểm ngoại lệ |
| zero-free region; zero density estimate; density hypothesis | miền không chứa không điểm; ước lượng mật độ không điểm; giả thuyết mật độ |
| convexity bound; subconvexity bound | cận theo tính lồi; cận dưới mức lồi (explained at its first use) |
| generalized Riemann hypothesis; Lindelöf hypothesis | giả thuyết Riemann tổng quát, as in T1; giả thuyết Lindelöf |
| Riemann's xi function; argument function S(T) | hàm xi Riemann; hàm acgumen S(T) |
| logarithmic integral; periodic Bernoulli function | tích phân lôgarit; hàm Bernoulli tuần hoàn |
| Newman's Tauberian theorem; Selberg's symmetry formula | định lý Tauber của Newman; công thức đối xứng Selberg |
| principal character; real character; primitive character | đặc trưng chính; đặc trưng thực; đặc trưng nguyên thủy |
| induced character modulo q | đặc trưng cảm sinh modulo q |
| conductor of a character; root number of a character | dẫn tử của đặc trưng, as in T2 (the conductor of an elliptic curve is độ dẫn); số gốc của đặc trưng |
| prime number theorem for arithmetic progressions; prime number race | định lý số nguyên tố cho cấp số cộng; cuộc đua số nguyên tố |
| explicit formula; Perron's formula; Mellin inversion | công thức tường minh; công thức Perron; phép nghịch đảo Mellin |
| effective, ineffective constant | hằng số hữu hiệu, hằng số không hữu hiệu; tính được stays for computability |
| exponential sum; type I sum; type II sum | tổng mũ, as in N8 and N10; tổng loại I; tổng loại II |
| Weyl differencing; Vaughan's identity | phép lấy hiệu Weyl; đồng nhất thức Vaughan |
| large sieve inequality; large sieve for characters | bất đẳng thức sàng lớn; sàng lớn cho đặc trưng |
| well-spaced points; Dirichlet polynomial | các điểm tách nhau (the definition says the distance $\delta$); đa thức Dirichlet |
| Landau's lemma; Mertens' theorems | bổ đề Landau; các định lý Mertens (định lý Mertens về tích Cauchy, used in D2, is another theorem) |
| Stirling's formula in the plane; Phragmén-Lindelöf theorem for a strip | công thức Stirling trong mặt phẳng phức; định lý Phragmén-Lindelöf cho một dải, as nguyên lý Phragmén-Lindelöf cho một hình quạt in N8 |
| level of distribution; modulus, moduli | mức phân bố; môđun |

### 5.24 Homological algebra (A10)

A10 fixed these words from its plan, before its chapters. The words of A6, F6, G5, A9 and G13 stay: phức xích, đối đồng điều, bổ đề con rắn, dãy khớp ngắn, giải thức xạ ảnh, săn biểu đồ, bó tựa mạch lạc, lược đồ afin, tích tensor. Section 5.21 rules: trình bày of a group, phần tử bất động, kéo lùi. When a chapter makes a word a registry concept, the registry term rules.

| English | Vietnamese |
|---|---|
| object; morphism; connecting morphism | vật; cấu xạ; cấu xạ nối (đồng cấu nối for modules, as in A6) |
| acyclic complex; acyclic object for a functor; acyclic resolution | phức acyclic; vật acyclic đối với một hàm tử; giải thức acyclic; the first use explains it: khớp ở mọi bậc, tức mọi nhóm đồng điều (hay đối đồng điều) đều bằng không |
| shift of a complex; shifted by $n$; dimension shifting | phép dịch chuyển phức; dịch chuyển $n$ bước; dịch chuyển số chiều |
| tensor product of complexes; Hom complex; total complex | tích tensor của các phức; phức Hom; phức toàn phần |
| sign rule; Koszul sign | quy tắc dấu; dấu Koszul |
| null-homotopic | đồng luân với $0$ |
| long exact cohomology sequence; Bockstein homomorphism | dãy khớp dài đối đồng điều; đồng cấu Bockstein |
| cone, cylinder of a morphism of complexes; degreewise split sequence | nón, trụ của một cấu xạ phức; dãy chẻ ra theo từng bậc |
| projective object; injective object; enough injectives | vật xạ ảnh; vật nội xạ; đủ vật nội xạ |
| comparison theorem for resolutions; horseshoe lemma; Schanuel's lemma | định lý so sánh các giải thức; bổ đề móng ngựa; bổ đề Schanuel |
| Grothendieck category; syzygy module; Hilbert's syzygy theorem | phạm trù Grothendieck; môđun syzygy; định lý syzygy của Hilbert |
| projective dimension; injective dimension; global dimension | chiều xạ ảnh; chiều nội xạ; chiều toàn cục |
| essential extension; injective hull | mở rộng cốt yếu; bao nội xạ, as in A6 |
| derived functor; left, right derived functor; derived limit | hàm tử dẫn xuất; hàm tử dẫn xuất trái, phải; giới hạn dẫn xuất |
| delta functor; effaceable functor; balanced bifunctor | $\delta$-hàm tử; hàm tử xóa được; song hàm tử cân bằng |
| Mittag-Leffler condition; Milnor exact sequence | điều kiện Mittag-Leffler; dãy khớp Milnor |
| sheaf cohomology; flasque sheaf; Mayer-Vietoris sequence for sheaves | đối đồng điều của bó; bó nhão; dãy Mayer-Vietoris cho bó |
| equivalence of module extensions; Baer sum | tương đương của các mở rộng môđun; tổng Baer |
| Yoneda extension; Yoneda product | mở rộng Yoneda; tích Yoneda |
| graded free resolution; universal coefficient theorem; Künneth theorem | giải thức tự do phân bậc; định lý hệ số phổ dụng; định lý Künneth |
| group cohomology; group homology; invariants; coinvariants | đối đồng điều của nhóm; đồng điều của nhóm; nhóm bất biến; nhóm đối bất biến |
| bar resolution; cocycle; coboundary | giải thức bar; đối chu trình; đối bờ |
| crossed homomorphism; factor set; crossed product algebra | đồng cấu chéo; hệ nhân tử; đại số tích chéo |
| extension with abelian kernel; coinduced module; Shapiro's lemma | mở rộng với hạt nhân abel; môđun đối cảm sinh; bổ đề Shapiro |
| restriction; corestriction; inflation | ánh xạ hạn chế; ánh xạ đối hạn chế; ánh xạ nâng từ nhóm thương, with (inflation) at the first use |
| inflation-restriction sequence; transgression | dãy nâng và hạn chế; ánh xạ vượt (transgression) |
| discrete module; Galois cohomology | môđun rời rạc; đối đồng điều Galois |
| Lie algebra cohomology; Whitehead's lemmas | đối đồng điều của đại số Lie; các bổ đề Whitehead |
| Hochschild cohomology; derivation into a bimodule; separable algebra | đối đồng điều Hochschild; phép suy dẫn vào một song môđun; đại số tách được |
| square zero extension; first order deformation; obstruction class | mở rộng có bình phương bằng $0$; biến dạng cấp một; lớp cản trở |
| spectral sequence; page; exact couple; convergence | dãy phổ; trang; cặp khớp; sự hội tụ |
| edge morphism; five-term exact sequence; extension problem | cấu xạ cạnh; dãy khớp năm số hạng; bài toán mở rộng |
| filtration; filtered complex; bounded filtration | bộ lọc; phức có lọc; bộ lọc bị chặn |
| change of rings spectral sequence; hyperderived functor | dãy phổ đổi vành; hàm tử siêu dẫn xuất |
| X spectral sequence; Hopf's formula; Čech complex | dãy phổ X; công thức Hopf; phức Čech |
| triangulated category; distinguished triangle; octahedral axiom | phạm trù tam giác; tam giác phân biệt; tiên đề bát diện |
| homological functor; triangulated functor; compact object | hàm tử đồng điều; hàm tử tam giác; vật compact |
| localization of a category; calculus of fractions; roof | địa phương hóa của một phạm trù; phép tính phân thức; mái |
| thick subcategory; Verdier quotient; homotopy colimit | phạm trù con dày; thương Verdier; đối giới hạn đồng luân |
| derived category; K-injective complex; hereditary ring | phạm trù dẫn xuất; phức K-nội xạ; vành di truyền |
| t-structure; heart; perfect complex | t-cấu trúc; tim của t-cấu trúc; phức hoàn hảo |
| total derived functor; adapted class; derived Hom | hàm tử dẫn xuất toàn phần; lớp tương thích với một hàm tử; Hom dẫn xuất |
| derived tensor product; projection formula | tích tensor dẫn xuất; công thức chiếu |
| tilting module, complex; derived equivalence; dg enhancement | môđun, phức nghiêng; tương đương dẫn xuất; nâng cấp dg |
| tower; inverse system; transition map; direct limit; directed system | tháp; hệ ngược; ánh xạ chuyển tiếp; giới hạn thuận; hệ định hướng |
| braid of a composite; cone triangle; periodic complex; exact hexagon | bện của một hợp thành; tam giác nón; phức tuần hoàn; lục giác khớp |
| $n$-torsion part; suspension; sequence of a triple; rotation | phần $n$-xoắn; phép treo; dãy của một bộ ba; phép xoay |
| minimal resolution; projective cover; finitistic dimension | giải thức tối tiểu; phủ xạ ảnh; chiều finitistic |
| skyscraper sheaf; soft sheaf; global section; gluing axiom; associated sheaf | bó chọc trời; bó mềm; lát cắt toàn cục; tiên đề dán; bó hóa của tiền bó |
| perfect ring; semiprimary ring; monomial algebra | vành hoàn chỉnh; vành nửa nguyên sơ; đại số đơn thức |
| coeffaceable functor; universal delta functor; divisible group | hàm tử đối xóa được; $\delta$-hàm tử phổ dụng; nhóm chia được |
| exponential sequence; principal logarithm; irreducible space | dãy mũ; lôgarit chính; không gian bất khả quy |
| splitting; splice of two sequences; Ext algebra; pushout; pullback | phép chẻ; dãy ghép; đại số Ext; đối tích thớ; tích thớ |
| regular sequence; Koszul homology; graded Betti numbers; Hilbert series | dãy chính quy; đồng điều Koszul; các số Betti phân bậc; chuỗi Hilbert |
| twisted cubic; pivot; depth; finite length; invariant factors | đường bậc ba xoắn; phần tử trụ; độ sâu; độ dài hữu hạn; nhân tử bất biến |
| direct factor conjecture; monomial conjecture; mixed characteristic | giả thuyết hạng tử trực tiếp; giả thuyết đơn thức; đặc số hỗn hợp |
| normalized cochain; augmentation ideal; norm element | đối xích chuẩn hóa; iđêan bổ sung; phần tử chuẩn |
| trivial module; permutation module; principal crossed homomorphism | môđun tầm thường; môđun hoán vị; đồng cấu chéo chính |
| cocycle condition; carry; central extension; Schur multiplier | điều kiện đối chu trình; số nhớ; mở rộng tâm; nhân tử Schur |
| periodic cohomology; Fox derivative; wreath product; end of a group | đối đồng điều tuần hoàn; đạo hàm Fox; tích bện; đầu của nhóm |
| separably closed field; perfect field; tower of fields; height function | trường đóng tách được; trường hoàn chỉnh; tháp các trường; hàm độ cao |
| formal deformation; rigid algebra; deformation quantization; associator | biến dạng hình thức; đại số cứng; lượng tử hóa biến dạng; hiệu kết hợp |
| Wedderburn's principal theorem; enveloping algebra | định lý chính của Wedderburn; đại số bao |
| layer; bigraded object; total degree; bidegree; derived couple | tầng; vật song phân bậc; bậc toàn phần; song bậc; cặp dẫn xuất |
| limit page; collapse; first quadrant; half plane; low corner; subquotient | trang giới hạn; suy biến; góc phần tư thứ nhất; nửa mặt phẳng; góc thấp; thương con |
| to live to page $r$; to survive; conditional convergence | sống đến trang $r$; sống sót; hội tụ có điều kiện |
| fibration; double cover; multiplicative filtration; adapted basis | thớ hóa; phủ hai lá; bộ lọc nhân tính; cơ sở thích hợp |
| staircase; exhaustive, complete filtration; internal degree | bậc thang; bộ lọc vét cạn, đầy đủ; bậc trong |
| balance of a bifunctor; dual numbers; Massey product; triple complex | tính cân bằng; các số đối ngẫu; tích Massey; phức ba |
| hyperhomology; nerve; refinement of a cover; alternating function | siêu đồng điều; thần kinh của phủ; phép làm mịn; hàm thay phiên |
| third object of a triangle; filling (TR3); split triangle; helix | vật thứ ba của tam giác; cách lấp; tam giác chẻ; đường xoắn ốc |
| triangulated subcategory; Grothendieck group; Brown representability | phạm trù con tam giác; nhóm Grothendieck; tính biểu diễn được của Brown |
| stable infinity-category; stable homotopy category; stable model category | $\infty$-phạm trù ổn định; phạm trù đồng luân ổn định; phạm trù mô hình ổn định |
| truncation triangle; telescope; left, right roof; K-projective complex | tam giác cắt cụt; ống lồng; mái trái, phải; phức K-xạ ảnh |
| tilted t-structure; torsion pair; perverse sheaf | t-cấu trúc nghiêng; cặp xoắn; bó nghịch |
| Serre functor; strong generator; line bundle; ample; canonical class | hàm tử Serre; vật sinh mạnh; phân thớ đường thẳng; dồi dào; lớp chính tắc |
| enhancement; dg category; quasi-equivalence | nâng cấp; phạm trù dg; tựa tương đương |
| path algebra; matrix unit; indecomposable module; dual complex | đại số đường đi; ma trận đơn vị cơ sở; môđun không phân tích được; phức đối ngẫu |
| principal block; multiplicity; condensed mathematics; liquid vector space | khối chính; bội; toán học cô đặc; không gian vectơ lỏng |

### 5.25 Harmonic analysis (N13)

N13 fixed these words from its plan, before its chapters. The words of N3, N5, N6 and N8 stay: hàm cực đại Hardy-Littlewood, bất đẳng thức kiểu yếu, biến đổi Hilbert, nhân tử Fourier, tích phân kỳ dị, tổng mũ, dải tần, đơn vị xấp xỉ. When a chapter makes a word a registry concept, the registry term rules.

| English | Vietnamese |
|---|---|
| dyadic cube; dyadic maximal function; stopping cubes | hình lập phương nhị phân; hàm cực đại nhị phân; các hình lập phương dừng |
| distribution function of a measurable function | hàm phân phối của một hàm đo được |
| weak Lᵖ space; weak type; strong type; restricted weak type | không gian Lᵖ yếu; kiểu yếu; kiểu mạnh; kiểu yếu hạn chế |
| rising sun lemma; Besicovitch covering theorem | bổ đề mặt trời mọc; định lý phủ Besicovitch |
| strong maximal function; radial majorant; nontangential limit | hàm cực đại mạnh; hàm trội xuyên tâm; giới hạn không tiếp tuyến |
| three lines theorem; Schur test | định lý ba đường thẳng; tiêu chuẩn Schur |
| Riesz-Thorin, Marcinkiewicz, Stein interpolation theorem | định lý nội suy Riesz-Thorin, Marcinkiewicz, Stein |
| sublinear operator; analytic family of operators | toán tử dưới tuyến tính; họ giải tích các toán tử |
| decreasing rearrangement; Lorentz space | bản sắp xếp lại giảm; không gian Lorentz |
| truncated singular integral; maximal Hilbert transform | tích phân kỳ dị bị cắt; biến đổi Hilbert cực đại |
| periodic conjugate function; discrete Hilbert transform | hàm liên hợp tuần hoàn; biến đổi Hilbert rời rạc |
| Carleson operator; X theorem, X inequality | toán tử Carleson; định lý X, bất đẳng thức X |
| Calderón-Zygmund decomposition, kernel, operator | phân tích, nhân, toán tử Calderón-Zygmund; an integral kernel is nhân, as in N8 and N9 |
| Hörmander's condition; cancellation condition; size condition | điều kiện Hörmander; điều kiện triệt tiêu; điều kiện về độ lớn |
| method of rotations; Riesz transform; T1 theorem | phương pháp quay; phép biến đổi Riesz; định lý T1 |
| Rademacher functions; Littlewood-Paley decomposition | các hàm Rademacher; phân tích Littlewood-Paley |
| square function | hàm bình phương; the school function $x^2$ stays hàm số bậc hai |
| vector-valued maximal inequality; band-limited function | bất đẳng thức cực đại cho hàm giá trị vectơ; hàm có băng tần giới hạn |
| lacunary sequence, series; gap | dãy thưa, chuỗi thưa; khoảng hở |
| sparse family; sparse sequence | họ thưa; dãy thưa, as in N6 and P4 |
| Lᵖ multiplier; ball multiplier; transference of multipliers | nhân tử Lᵖ; nhân tử hình cầu; phép chuyển các nhân tử |
| Bessel potential space; Riesz potential | không gian thế vị Bessel; thế vị Riesz |
| oscillation; bounded mean oscillation; vanishing mean oscillation | dao độ; dao độ trung bình bị chặn (BMO); dao độ trung bình triệt tiêu (VMO) |
| sharp maximal function; good lambda inequality | hàm cực đại sharp (dấu $\sharp$); bất đẳng thức lambda tốt |
| Carleson measure; paraproduct | độ đo Carleson; tích para (một phần của tích $fg$) |
| commutator with a function | hoán tử với một hàm |
| H¹ atom; atomic decomposition; real Hardy space | nguyên tử H¹; phân tích nguyên tử; không gian Hardy thực |
| grand maximal function; duality of H¹ and BMO; div-curl theorem | hàm cực đại lớn; đối ngẫu giữa H¹ và BMO; định lý div-curl |
| weight function; weighted inequality; Muckenhoupt weight; A_p weight | hàm trọng; bất đẳng thức có trọng; trọng Muckenhoupt; trọng A_p |
| reverse Hölder property; doubling measure | tính chất Hölder ngược; độ đo nhân đôi |
| Jones factorization; Rubio de Francia algorithm; extrapolation | phân tích Jones; thuật toán Rubio de Francia; ngoại suy |
| oscillatory integral; phase; amplitude | tích phân dao động; pha; biên độ |
| nonstationary phase; stationary phase | pha không dừng; pha dừng |
| spherical maximal function; Gauss circle problem | hàm cực đại mặt cầu; bài toán đường tròn Gauss |
| restriction problem; extension operator of a surface; TT* method | bài toán hạn chế; toán tử thác triển của một mặt; phương pháp TT* |
| Knapp example; Bochner-Riesz mean | ví dụ Knapp; trung bình Bochner-Riesz |
| Kakeya needle problem; Besicovitch set; Perron tree; Kakeya set conjecture | bài toán cái kim Kakeya; tập Besicovitch; cây Perron; giả thuyết tập Kakeya |

### 5.26 Unbounded operators and spectral theory (N12)

N12 fixed these words from its plan, before its chapters. The words of N7, A2, C8 and A9 stay: toán tử đóng, có miền xác định trù mật, tự liên hợp, phổ điểm, phổ liên tục, phổ dư, giải thức của toán tử, phép tính hàm, nửa song tuyến, dao động tử điều hòa, trạng thái liên kết. When a chapter makes a word a registry concept, the registry term rules.

| English | Vietnamese |
|---|---|
| unbounded operator; densely defined operator; domain | toán tử không bị chặn; toán tử có miền xác định trù mật; miền xác định |
| graph norm; closable operator; closure of an operator; core | chuẩn đồ thị; toán tử đóng hóa được; bao đóng của toán tử; lõi của toán tử |
| resolvent set; resolvent; essential range | tập giải; giải thức của toán tử; miền giá trị cốt yếu |
| symmetric operator; essentially self-adjoint operator | toán tử đối xứng; toán tử tự liên hợp cốt yếu |
| deficiency indices; deficiency subspace | chỉ số khuyết; không gian con khuyết |
| self-adjoint extension; von Neumann's extension theorem | mở rộng tự liên hợp; định lý mở rộng von Neumann |
| Friedrichs extension; Krein extension | mở rộng Friedrichs; mở rộng Krein |
| Cayley transform; limit point case; limit circle case | phép biến đổi Cayley; trường hợp điểm giới hạn; trường hợp đường tròn giới hạn |
| spectral measure; projection-valued measure; resolution of the identity | độ đo phổ; độ đo giá trị phép chiếu; phân tích đơn vị |
| Borel functional calculus; spectral theorem | phép tính hàm Borel; định lý phổ |
| cyclic vector; pure point spectrum | vectơ cyclic; phổ điểm thuần túy |
| absolutely continuous spectrum; singular continuous spectrum | phổ liên tục tuyệt đối; phổ kỳ dị liên tục |
| strongly commuting operators; joint spectral measure; compact resolvent | các toán tử giao hoán mạnh; độ đo phổ đồng thời; giải thức compact |
| strongly continuous unitary group; one-parameter unitary group | nhóm unita liên tục mạnh; nhóm unita một tham số |
| generator of a unitary group, of a semigroup | toán tử sinh |
| creation operator; annihilation operator; ladder operator | toán tử sinh hạt; toán tử hủy hạt; toán tử bậc thang, because toán tử sinh is the generator |
| Trotter product formula | công thức tích Trotter |
| semibounded operator; sesquilinear form; closed form | toán tử bị chặn một phía; dạng nửa song tuyến; dạng đóng |
| form domain; form core; representation theorem for forms | miền xác định của dạng; lõi của dạng; định lý biểu diễn cho dạng |
| Dirichlet Laplacian; Neumann Laplacian | toán tử Laplace Dirichlet; toán tử Laplace Neumann |
| relatively bounded; relative bound; relatively compact perturbation | bị chặn tương đối; cận tương đối; nhiễu loạn compact tương đối |
| Riesz projection; analytic family of type (A) | phép chiếu Riesz; họ giải tích kiểu (A) |
| norm resolvent convergence; strong resolvent convergence | hội tụ theo chuẩn của giải thức; hội tụ mạnh của giải thức |
| point interaction; delta potential; potential | tương tác điểm; thế delta; thế |
| discrete spectrum; essential spectrum; Weyl sequence | phổ rời rạc; phổ cốt yếu; dãy Weyl |
| spectral band; spectral gap; Floquet-Bloch decomposition | dải phổ; khe phổ; phân tích Floquet-Bloch |
| min-max principle; eigenvalue counting function | nguyên lý min-max; hàm đếm trị riêng |
| Dirichlet-Neumann bracketing | phép kẹp Dirichlet-Neumann |
| Schrödinger operator; quantum harmonic oscillator | toán tử Schrödinger; dao động tử điều hòa lượng tử |
| canonical commutation relations; hydrogen atom | các hệ thức giao hoán chính tắc; nguyên tử hiđrô |
| quantum virial theorem; ground state; bound state | định lý virial lượng tử; trạng thái cơ bản; trạng thái liên kết |
| Schatten class; trace ideal; heat trace | lớp Schatten; iđêan vết; vết nhiệt |
| Birman-Schwinger principle; Karamata's Tauberian theorem | nguyên lý Birman-Schwinger; định lý Tauber của Karamata |
| wave operator; asymptotic completeness; Cook's method | toán tử sóng; tính đầy đủ tiệm cận; phương pháp Cook |
| scattering operator; scattering matrix; scattering resonance | toán tử tán xạ; ma trận tán xạ; cộng hưởng tán xạ |
| Jost solution; transmission coefficient; reflection coefficient | nghiệm Jost; hệ số truyền qua; hệ số phản xạ |

### 5.27 Schemes (G13)

These words were decided before Chapter 1. They hold for the whole volume.

| English | Vietnamese |
|---|---|
| stalk; fibre of a morphism over a point | thớ; thớ. Write "thớ của bó" where both occur |
| fibre $F(x)$ of a sheaf of modules | thớ thặng dư; the first use says that it is the fibre $F(x)$ |
| coherent, quasi-coherent sheaf | bó mạch lạc, bó tựa mạch lạc (never nhất quán, which is "consistent") |
| twisting sheaf; twist; torsion | bó xoắn Serre; phép xoắn; môđun xoắn, phần xoắn |
| descent; descent datum | phép hạ xuống; dữ liệu hạ xuống. The descent of Fermat stays phép xuống thang |
| irrelevant ideal | iđêan không liên quan |
| open, closed immersion of schemes | phép nhúng mở, phép nhúng đóng; one sentence gives the English word. In G4 and G8 an immersion is phép dìm |
| unit of a ring; unit of an adjunction; unit ideal | phần tử khả nghịch; đơn vị của phép liên hợp; iđêan đơn vị |

### 5.28 Riemannian geometry (G8)

These words were decided before Chapter 1. They hold for the whole volume.

| English | Vietnamese |
|---|---|
| flat (connection, torus, manifold, strip) | phẳng. G3 calls the surface case mặt dẹt; G8 says once that it is the same notion |
| Hessian on a Riemannian manifold | dạng Hesse trên đa tạp Riemann |
| connection; connected | một liên thông; đa tạp liên thông |
| metric; section; identity of Bianchi | mêtric; lát cắt; đồng nhất thức Bianchi |
| submersion; immersion; embedding | phép ngập; phép dìm; phép nhúng |

### 5.29 Local fields (T5)

T5 fixed these words from its plan, before its chapters. The words of T1, T2, A5, A7 and A10 stay: vành định giá rời rạc, phần tử đơn trị hóa, trường thặng dư, nhóm giá trị, bổ sung đầy đủ, siêu mêtric, chỗ, dẫn tử, công thức tích, nhóm phân rã, nhóm quán tính, phần tử Frobenius, kết thức, tổng Gauss. When a chapter makes a word a registry concept, the registry term rules.

| English | Vietnamese |
|---|---|
| absolute value; trivial; archimedean; nonarchimedean | giá trị tuyệt đối; tầm thường; Archimedes; phi Archimedes, as in T2 |
| valued field; valuation; discrete, dense value group | trường có giá trị tuyệt đối (it can be archimedean, so not trường định giá); định giá; nhóm giá trị rời rạc, trù mật |
| completion of a field; complete field | bổ sung đầy đủ; trường đầy đủ. An I-adic completion stays đầy đủ hóa $I$-adic |
| an absolute value extends to a field $L$; extension of a field | giá trị tuyệt đối thác triển lên $L$; mở rộng của một trường |
| place of a field; the place $w$ lies over $v$; bad place | chỗ của một trường; chỗ $w$ nằm trên $v$; chỗ xấu |
| weak approximation theorem; Gauss norm | định lý xấp xỉ yếu; chuẩn Gauss |
| disc; center; nested; isosceles rule | đĩa; tâm; lồng nhau; quy tắc tam giác cân |
| unit; group of units; higher unit group; principal unit | phần tử khả nghịch; nhóm các phần tử khả nghịch; nhóm khả nghịch bậc cao; phần tử khả nghịch chính |
| level of a filtration; critical level; index of a subgroup | mức; mức tới hạn; chỉ số của nhóm con |
| formal Laurent series; expansion in a uniformizer; digit | chuỗi Laurent hình thức; khai triển theo một phần tử đơn trị hóa; chữ số |
| set of representatives; carry; precision | hệ đại diện; số nhớ; độ chính xác |
| local field; global field; normalized absolute value | trường địa phương; trường toàn cục; giá trị tuyệt đối chuẩn hóa |
| Hensel's lemma for factorizations; henselian ring; to lift | bổ đề Hensel cho phân tích nhân tử; vành Hensel; nâng |
| zero of a polynomial in one variable; zero of a system, zero of a form | nghiệm, for each of them. Không điểm stays for functions |
| primitive zero; smooth zero; singular zero | nghiệm nguyên thủy; nghiệm trơn; nghiệm kỳ dị |
| Teichmüller representative; coefficient field | đại diện Teichmüller; trường hệ số |
| equal characteristic; mixed characteristic | đặc số bằng nhau; đặc số hỗn hợp, as in A10 |
| $p$-adic logarithm; $p$-adic exponential | lôgarit $p$-adic; hàm mũ $p$-adic |
| square class | lớp bình phương |
| ramification index, residue degree, defect of an extension | chỉ số phân nhánh, bậc thặng dư, độ khuyết của một mở rộng |
| Newton polygon; side; slope; residual polynomial | đa giác Newton; cạnh; hệ số góc; đa thức thặng dư |
| Krasner's lemma; $p$-adic complex numbers; continuity of roots | bổ đề Krasner; số phức $p$-adic; tính liên tục của các nghiệm |
| ramified; unramified; totally ramified extension | mở rộng phân nhánh; không phân nhánh; phân nhánh hoàn toàn |
| tamely ramified; wildly ramified | phân nhánh hiền (as biên hiền); phân nhánh hoang dã |
| maximal unramified extension; Serre's mass formula | mở rộng không phân nhánh cực đại; công thức khối lượng Serre |
| Eisenstein polynomial | đa thức Eisenstein |
| ramification group; inertia group; wild inertia group | nhóm phân nhánh; nhóm quán tính; nhóm quán tính hoang dã |
| ramification break; jump of a step function | điểm nhảy phân nhánh; bước nhảy của một hàm bậc thang |
| lower numbering; upper numbering; Herbrand function | cách đánh số dưới; cách đánh số trên; hàm Herbrand |
| Hasse-Arf theorem | định lý Hasse-Arf |
| different, discriminant of an extension; Hilbert's formula for the different | iđêan sai phân, biệt thức của một mở rộng; công thức Hilbert cho iđêan sai phân |
| trace form; dual under the trace form | dạng vết; đối ngẫu theo dạng vết |
| Witt polynomial; Witt vector; truncated Witt vector | đa thức Witt; vectơ Witt; vectơ Witt cắt cụt |
| ghost component; ghost map | thành phần ma; ánh xạ ma. The first use gives the English word |
| Verschiebung; Frobenius | Verschiebung, not translated, explained as phép dịch; Frobenius |
| perfect field; perfect ring; strict $p$-ring | trường hoàn chỉnh; vành hoàn chỉnh; $p$-vành ngặt |
| tilt; perfectoid field; Fontaine's map $\theta$ | bản nghiêng (the first use adds tilt); trường perfectoid; ánh xạ $\theta$ của Fontaine |
| Chevalley-Warning theorem; $C_r$ field | định lý Chevalley-Warning; trường $C_r$ |
| Carlitz module; reciprocity law for polynomials | môđun Carlitz; luật thuận nghịch cho đa thức |
| form of degree $d$; quadratic form; rank | dạng bậc $d$; dạng toàn phương; hạng |
| a form represents $a$; value of a form | dạng biểu diễn $a$; giá trị của dạng |
| isotropic form; anisotropic form; isotropic vector | dạng đẳng hướng; dạng không đẳng hướng; vectơ đẳng hướng |
| universal form; hyperbolic form; hyperbolic plane | dạng phổ dụng; dạng hyperbolic; mặt phẳng hyperbolic |
| orthogonal sum; to split off; diagonal form | tổng trực giao; tách ra; dạng chéo |
| Witt's cancellation theorem; Witt index | định lý giản ước Witt; chỉ số Witt |
| Hilbert symbol; Hasse invariant; norm group | ký hiệu Hilbert; bất biến Hasse; nhóm chuẩn |
| bimultiplicative | nhân tính theo từng biến |
| product formula for the Hilbert symbol | công thức tích cho ký hiệu Hilbert |
| local-global principle, Hasse principle | nguyên lý địa phương-toàn cục, nguyên lý Hasse, as in T2 and T4 |
| Meyer's theorem; Davenport-Cassels lemma | định lý Meyer; bổ đề Davenport-Cassels |
| equation of Lind and Reichardt | phương trình Lind-Reichardt |
| definite form; indefinite form; genus of a form | dạng xác định; dạng không xác định; giống của một dạng |
| triangular number; three-square theorem | số tam giác; định lý ba bình phương |
| matrix algebra; quaternion algebra; division algebra | đại số ma trận; đại số quaternion; đại số chia |

### 5.30 Ergodic theory (N16)

These words were decided before Chapter 1. They hold for the whole volume. The words of N6, N10, P3 and P4 stay: độ đo ảnh, độ đo có mật độ, hầu khắp nơi, tập không của độ đo, trung bình Birkhoff, ergodic duy nhất, tập cực tiểu, điểm hồi quy, định lý hồi quy Poincaré, phép dịch (N10 writes it for the shift; the registry has ánh xạ dịch chuyển for shift map), tập trụ, phân phối dừng, xích Markov. When a chapter makes a word a registry concept, the registry term rules.

| English | Vietnamese |
|---|---|
| to keep, to preserve a measure; measure-preserving map, transformation, system | bảo toàn một độ đo; ánh xạ, phép biến đổi, hệ bảo toàn độ đo |
| conservative map; conservative, dissipative part | ánh xạ không tiêu tán; phần không tiêu tán, phần tiêu tán. Never "bảo toàn" here: it would read as measure-preserving. The first use gives the English word. N2 and N4 keep trường bảo toàn and hệ bảo toàn for a conserved energy |
| invariant measure, set, function, density | độ đo, tập, hàm, mật độ bất biến |
| invertible system; modulo null sets | hệ khả nghịch; sai khác một tập không |
| standard probability space; standard system | không gian xác suất chuẩn; hệ chuẩn |
| law (of a random variable, a chain, a return time) | phân phối |
| toral map; toral endomorphism; cat map | ánh xạ của xuyến; tự đồng cấu của xuyến; ánh xạ con mèo. Write "xuyến" as N10 does, not "hình xuyến" |
| rotation, translation (of the circle, of the torus) | phép quay, phép tịnh tiến |
| Bernoulli shift; Markov shift; one-sided, two-sided | phép dịch Bernoulli; phép dịch Markov; một phía, hai phía |
| transfer operator; Koopman operator | toán tử chuyển; toán tử Koopman |
| skew product; product system | tích lệch; hệ tích |
| factor (of a system); factor map; extension | nhân tử; ánh xạ nhân tử; mở rộng |
| natural extension; history of a point | mở rộng tự nhiên; lịch sử của một điểm |
| isomorphism of systems | đẳng cấu giữa các hệ |
| Gauss map of continued fractions; golden map; Boole's map | ánh xạ Gauss của liên phân số; ánh xạ vàng; ánh xạ Boole |
| baker's map; interval exchange | ánh xạ thợ làm bánh; phép hoán vị các đoạn |
| ergodic; ergodicity; ergodic theorem | ergodic; tính ergodic; định lý ergodic |
| mixing, strongly mixing; weakly mixing; mixing of order $k$ | trộn, trộn mạnh; trộn yếu; trộn bậc $k$. The noun is tính trộn |
| return time to a set; mean return time; first return | thời gian quay lại một tập; thời gian quay lại trung bình; lần quay lại đầu tiên |
| induced transformation, induced map | phép biến đổi cảm sinh, ánh xạ cảm sinh |
| Rokhlin tower; base, level, height of a tower | tháp Rokhlin; đáy, tầng, chiều cao của tháp |
| wandering set; syndetic set | tập lang thang; tập syndetic (the first use explains it: các khoảng hở có độ dài bị chặn) |
| aperiodic system | hệ không tuần hoàn |
| multiple recurrence; arithmetic progression | hồi quy bội; cấp số cộng |
| generic point of a measure | điểm điển hình của một độ đo. "điểm tổng quát" is only the point of a scheme |
| ergodic decomposition; ergodic component | phân tích ergodic; thành phần ergodic |
| entropy of a system, of a partition; generating partition | entropy của một hệ, của một phân hoạch; phân hoạch sinh |
| discrete, continuous spectrum | phổ rời rạc, phổ liên tục |
| amenable group; Følner sequence | nhóm amenable; dãy Følner |

### 5.31 Lie groups (G12)

These words were decided from the plan (docs/plan/67_g12.md), before the Vietnamese pages. They hold for the whole volume. The words of G4 Chapter 12, A9, G5, G8, N6 and N7 stay, and so does the table of section 5.21. When a chapter makes a word a registry concept, the registry term rules.

Words that need a choice:

| English | Vietnamese |
|---|---|
| torus (as a group); maximal torus of a compact group | xuyến (the surface stays mặt xuyến); xuyến tối đại của nhóm compact. A9 Chapter 12 says hình xuyến tối đại; G12 says once that it is the same notion |
| root; weight; coroot; cocharacter | nghiệm; trọng; đối nghiệm; đối đặc trưng. A solution of an equation is nghiệm của phương trình where both occur |
| lattice; coset of a lattice; covolume; cocompact lattice | dàn; lớp kề của dàn; đối thể tích; dàn đối compact |
| modular function $\Delta_G$; unimodular group; unimodular lattice | hàm modula; nhóm unimodular; dàn unimodular. The modular group SL(2, ℤ) stays nhóm modula, as in N5 |
| restriction; restricted root | thu hẹp; nghiệm thu hẹp |
| character (of a representation) | đặc trưng; characteristic of a field is đặc số |
| representation; representative function; representative of a coset | biểu diễn; hàm biểu diễn; đại diện. A presentation of a group is trình bày |
| Lie subgroup; Lie subalgebra | nhóm con Lie; đại số Lie con, as in A9 |
| type of a self-dual representation; type of a Dynkin diagram | kiểu |
| section of a bundle; leaf of a foliation | lát cắt; lá |
| conjugate elements; conjugation of a complex algebra; conjugacy class | liên hợp; phép liên hợp phức; lớp liên hợp |
| neutral element; identity matrix; identity component | phần tử đơn vị; ma trận đơn vị; thành phần đơn vị |
| connected component; component of a vector | thành phần liên thông; thành phần |
| scalar product; inner product | tích vô hướng; tích trong for a Hermitian one |
| onto; one to one; faithful | toàn ánh; đơn ánh; trung thành |
| turn (about an axis); rotation; boost; motion of ℝⁿ | phép xoay; phép quay; phép tăng tốc; phép dời hình |
| integrate a homomorphism of Lie algebras; integral weight; integer point | tích phân hóa; trọng nguyên; điểm nguyên |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | compact symplectic group; identity component | nhóm symplectic compact; thành phần đơn vị |
| 1 | semidirect product of Lie groups; Heisenberg group; Poincaré group | tích nửa trực tiếp của các nhóm Lie; nhóm Heisenberg; nhóm Poincaré |
| 1 | adjoint representation of a Lie group; complex Lie group; real form | biểu diễn phụ hợp của nhóm Lie; nhóm Lie phức; dạng thực |
| 2 | derivative of the exponential map; Baker-Campbell-Hausdorff formula | đạo hàm của ánh xạ mũ; công thức Baker-Campbell-Hausdorff |
| 2 | coordinates of the first / second kind | tọa độ loại một / loại hai |
| 2 | group with no small subgroups; locally isomorphic groups | nhóm không có nhóm con nhỏ; các nhóm đẳng cấu địa phương |
| 3 | Lie subgroup; coset space of a Lie group; principal bundle | nhóm con Lie; không gian lớp kề của nhóm Lie; phân thớ chính |
| 3 | Stiefel manifold; flag manifold; polar decomposition of a matrix group | đa tạp Stiefel; đa tạp cờ; phân tích cực của nhóm ma trận |
| 4 | universal covering group; Lie correspondence; Lie's third theorem | nhóm phủ phổ dụng; tương ứng Lie; định lý thứ ba của Lie |
| 4 | integration of a Lie algebra homomorphism; spin group | tích phân hóa đồng cấu đại số Lie; nhóm spin |
| 5 | left Haar measure; modular function; unimodular group | độ đo Haar trái; hàm modula; nhóm unimodular |
| 5 | Weil's integration formula; compact Lie algebra | công thức tích phân Weil; đại số Lie compact |
| 6 | continuous representation; character of a continuous representation | biểu diễn liên tục; đặc trưng của biểu diễn liên tục |
| 6 | harmonic polynomial; Wigner matrix; type of a self-dual representation | đa thức điều hòa; ma trận Wigner; kiểu của biểu diễn tự đối ngẫu |
| 7 | matrix coefficient of a representation; representative function | hệ số ma trận của biểu diễn; hàm biểu diễn |
| 7 | convolution on a compact group; regular representation on $L^2(G)$ | tích chập trên nhóm compact; biểu diễn chính quy trên $L^2(G)$ |
| 7 | Peter-Weyl theorem; faithful / induced representation of a compact group | định lý Peter-Weyl; biểu diễn trung thành / cảm sinh của nhóm compact |
| 8 | maximal torus of a compact group; topological generator | xuyến tối đại của nhóm compact; phần tử sinh tôpô |
| 8 | rank of a compact Lie group; Weyl group of a maximal torus | hạng của nhóm Lie compact; nhóm Weyl của xuyến tối đại |
| 8 | root of a compact Lie group; regular element of a compact Lie group | nghiệm của nhóm Lie compact; phần tử chính quy của nhóm Lie compact |
| 9 | Weyl integration formula; analytically integral weight | công thức tích phân Weyl; trọng nguyên giải tích |
| 9 | cocharacter lattice; Gelfand-Tsetlin pattern | dàn đối đặc trưng; mẫu Gelfand-Tsetlin |
| 10 | compact real form; simple compact Lie group; octonions | dạng thực compact; nhóm Lie compact đơn; octonion |
| 10 | root datum / dual root datum of a compact group | dữ liệu nghiệm / dữ liệu nghiệm đối ngẫu của nhóm compact |
| 11 | Cartan involution; Cartan decomposition; Iwasawa decomposition | phép đối hợp Cartan; phân tích Cartan; phân tích Iwasawa |
| 11 | restricted root; real rank | nghiệm thu hẹp; hạng thực |
| 11 | standard parabolic subgroup of a semisimple Lie group | nhóm con parabolic chuẩn của nhóm Lie nửa đơn |
| 11 | Bruhat decomposition of a real semisimple group | phân tích Bruhat của nhóm nửa đơn thực |
| 12 | lattice in a Lie group; covolume of a discrete subgroup; Siegel set | dàn trong nhóm Lie; đối thể tích của nhóm con rời rạc; tập Siegel |
| 12 | space of unimodular lattices; Mahler's compactness criterion | không gian các dàn unimodular; tiêu chuẩn compact Mahler |

Words of the running text:

| English | Vietnamese |
|---|---|
| structure constants; constant rank; leaf through $e$ | hằng số cấu trúc; hạng hằng; lá qua $e$ |
| exact sequence; homotopic to a constant; closed path | dãy khớp; đồng luân với hằng; đường đóng |
| Hilbert's fifth problem; approximate group | bài toán thứ năm của Hilbert; nhóm xấp xỉ |
| splitting method; rotation vector; Euler angles | phương pháp tách; vectơ quay; các góc Euler |
| left-invariant form of top degree; random rotation; random matrix | dạng bất biến trái bậc cao nhất; phép quay ngẫu nhiên; ma trận ngẫu nhiên |
| averaging over a group; Weyl's trick; complete reducibility | lấy trung bình trên một nhóm; thủ thuật Weyl; tính hoàn toàn khả quy |
| class function; Schur's lemma; Frobenius reciprocity | hàm lớp; bổ đề Schur; luật thuận nghịch Frobenius |
| random walk; Laplace operator; Legendre polynomial | bước ngẫu nhiên; toán tử Laplace; đa thức Legendre |
| dense subgroup; singular element; degree of a map | nhóm con trù mật; phần tử kỳ dị; bậc của ánh xạ |
| central subgroup; finite cover; inner automorphism | nhóm con nằm trong tâm; phủ hữu hạn; tự đẳng cấu trong |
| highest weight; dominant weight; alternating sum | trọng cao nhất; trọng trội; tổng đan dấu |
| Schur polynomial; branching rule; line bundle | đa thức Schur; quy tắc rẽ nhánh; phân thớ đường thẳng |
| maximal compact subgroup; half-plane; flat (a flat subspace) | nhóm con compact tối đại; nửa mặt phẳng; phẳng |
| reduction of a basis; shortest vector; primitive vector | rút gọn một cơ sở; vectơ ngắn nhất; vectơ nguyên thủy |
| badly approximable number; mean value formula; quadratic form | số xấp xỉ kém; công thức giá trị trung bình; dạng toàn phương |

### 5.32 High-dimensional probability (P8)

These words were decided from the plan (docs/plan/69_p8.md), before the Vietnamese pages. They hold for the whole volume. The words of P1, P3, P4, D4, C5, C6 and N7 stay, and so does the table of section 5.21. When a chapter makes a word a registry concept, the registry term rules.

Words that need a choice:

| English | Vietnamese |
|---|---|
| sub-Gaussian; sub-exponential | dưới Gauss, as in C5 and D4; dưới mũ |
| tail; light tail; heavy tail; tail bound | đuôi; đuôi nhẹ; đuôi nặng; cận đuôi |
| concentration; is concentrated near its mean; almost constant | sự tập trung; tập trung quanh kỳ vọng; gần như hằng số |
| mean (of a random variable); law | kỳ vọng; phân phối, as in P3. A mean of data is trung bình |
| supremum (of a process, over a set) | cận trên đúng |
| random sign; vector of random signs | dấu ngẫu nhiên; vectơ gồm các dấu ngẫu nhiên |
| net; ε-net; covering number; packing number | lưới; ε-lưới; số phủ; số xếp, as cận xếp cầu in D5 |
| chaining; generic chaining; chain (of approximations) | phương pháp xâu chuỗi, as in D4; phương pháp xâu chuỗi tổng quát; chuỗi xấp xỉ. A Markov chain is xích Markov |
| majorizing measure | độ đo trội, as in D4 |
| to shatter; shattered set | tách hoàn toàn; tập bị tách hoàn toàn. A class of sets tách hoàn toàn a finite set if it cuts out every subset of it |
| VC dimension; statistical dimension; intrinsic dimension; dimension of a space | số chiều VC; số chiều thống kê; số chiều nội tại; số chiều |
| rank; effective rank | hạng; hạng hữu hiệu |
| decoupling; coupling | phép tách rời; ghép cặp, as in P1 |
| transport; transportation cost; optimal transport | vận tải; chi phí vận tải; vận tải tối ưu. The transport equation stays phương trình vận chuyển |
| entropy functional; relative entropy; entropy integral | phiếm hàm entropy; entropy tương đối; tích phân entropy |
| universal constant; up to a constant factor; sharp up to a constant | hằng số tuyệt đối; sai khác một nhân tử hằng số; chặt, sai khác một hằng số |
| sketch (of a matrix); sample; draw; measurement | bản phác thảo; mẫu; lần lấy mẫu; phép đo |
| sparse; recovery; exact recovery | thưa; khôi phục, as in C6; khôi phục chính xác |
| separable (process, space) | khả li |
| increment; path; process | gia số; quỹ đạo; quá trình |
| Gauss space; standard Gaussian vector; Gaussian matrix | không gian Gauss; vectơ Gauss chuẩn tắc; ma trận Gauss |
| comparison; interpolation | sự so sánh; phép nội suy |
| self-bounding | tự chặn |
| class (of sets, of functions) | lớp |
| convex body; random section; semicircle law | vật thể lồi (the theorem of T2 keeps its name, định lý Minkowski về vật lồi); lát cắt ngẫu nhiên; luật nửa đường tròn |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | sub-Gaussian norm; sub-exponential norm; Orlicz norm | chuẩn dưới Gauss; chuẩn dưới mũ; chuẩn Orlicz |
| 1 | Khinchin's inequality for sub-Gaussian sums; Bernstein's inequality for sums; Bennett's inequality | bất đẳng thức Khinchin cho tổng dưới Gauss; bất đẳng thức Bernstein cho tổng; bất đẳng thức Bennett |
| 2 | isotropic random vector; sub-Gaussian vector | vectơ ngẫu nhiên đẳng hướng; vectơ dưới Gauss |
| 2 | Poincaré-Maxwell-Borel theorem; Grothendieck's inequality | định lý Poincaré-Maxwell-Borel; bất đẳng thức Grothendieck |
| 3 | concentration of measure; concentration function; Gaussian concentration inequality | sự tập trung độ đo; hàm tập trung; bất đẳng thức tập trung Gauss |
| 3 | spherical cap; Gaussian isoperimetric inequality | chỏm cầu; bất đẳng thức đẳng chu Gauss |
| 4 | convex distance on a product space; convex distance inequality | khoảng cách lồi trên không gian tích; bất đẳng thức khoảng cách lồi |
| 5 | Efron-Stein inequality; Gaussian Poincaré inequality; Pinsker's inequality | bất đẳng thức Efron-Stein; bất đẳng thức Poincaré Gauss; bất đẳng thức Pinsker |
| 5 | entropy functional; entropy method; Herbst argument | phiếm hàm entropy; phương pháp entropy; lập luận Herbst |
| 5 | logarithmic Sobolev inequality, log-Sobolev inequality | bất đẳng thức Sobolev lôgarit, bất đẳng thức log-Sobolev |
| 5 | self-bounding function; transportation cost inequality | hàm tự chặn; bất đẳng thức chi phí vận tải |
| 6 | covering number; packing number; decoupling | số phủ; số xếp; phép tách rời |
| 6 | Hanson-Wright inequality; Davis-Kahan theorem; stochastic block model | bất đẳng thức Hanson-Wright; định lý Davis-Kahan; mô hình khối ngẫu nhiên |
| 7 | Loewner order; operator monotone function | thứ tự Loewner; hàm đơn điệu toán tử |
| 7 | Golden-Thompson inequality; Lieb's concavity theorem | bất đẳng thức Golden-Thompson; định lý Lieb về tính lõm |
| 7 | matrix Bernstein / Chernoff / Khinchin inequality | bất đẳng thức Bernstein / Chernoff / Khinchin cho ma trận |
| 7 | effective rank, intrinsic dimension of a matrix | hạng hữu hiệu, số chiều nội tại của ma trận |
| 8 | canonical metric of a process; Gaussian integration by parts; Gaussian interpolation | mêtric chính tắc của quá trình; tích phân từng phần Gauss; phép nội suy Gauss |
| 8 | Slepian's / Sudakov-Fernique / Gordon's / Chevet's inequality | bất đẳng thức Slepian / Sudakov-Fernique / Gordon / Chevet |
| 8 | Sudakov minoration; Gaussian width; Gordon's escape theorem | cận dưới Sudakov; độ rộng Gauss; định lý thoát Gordon |
| 9 | empirical measure; empirical process; symmetrization inequality | độ đo thực nghiệm; quá trình thực nghiệm; bất đẳng thức đối xứng hóa |
| 9 | Rademacher complexity; contraction principle for Rademacher averages | độ phức tạp Rademacher; nguyên lý co cho trung bình Rademacher |
| 9 | shattered set; VC dimension; growth function of a class; Sauer-Shelah lemma | tập bị tách hoàn toàn; số chiều VC; hàm tăng trưởng của một lớp; bổ đề Sauer-Shelah |
| 9 | uniform law of large numbers | luật số lớn đều |
| 10 | process with sub-Gaussian increments; separable process | quá trình có gia số dưới Gauss; quá trình khả li |
| 10 | chaining; Dudley's inequality; entropy integral | phương pháp xâu chuỗi; bất đẳng thức Dudley; tích phân entropy |
| 10 | chain; link; parent of a point; net of a level; version | chuỗi; mắt xích; điểm cha của một điểm; lưới thứ k; bản sửa đổi |
| 10 | separable version; separating set; union bound; metric entropy | bản sửa đổi khả li; tập tách; cận hợp; entropy mêtric |
| 10 | modulus of continuity; dyadic points; tent function; greedy net; stationary | môđun liên tục; các điểm nhị phân; hàm hình lều; lưới tham lam; dừng |
| 11 | descent cone; statistical dimension; exact recovery | nón giảm; số chiều thống kê; khôi phục chính xác |
| 11 | covariance matrix; sample; gap (of eigenvalues); first principal component | ma trận hiệp phương sai; mẫu; khe; thành phần chính thứ nhất |
| 11 | coupon collector; scaled basis; support; sparse; nearly sparse | bài toán sưu tầm phiếu; cơ sở nhân với √n; giá; thưa; gần thưa |
| 11 | convex program; linear program; basis pursuit; compressed sensing (as in C6) | quy hoạch lồi; quy hoạch tuyến tính; theo đuổi cơ sở; lấy mẫu nén |
| 11 | restricted isometry; restricted isometry constant (as in C6) | tính đẳng cự hạn chế; hằng số đẳng cự hạn chế |
| 11 | section; chord; codimension; translate; noise level | lát cắt; dây cung; số đối chiều; tập tịnh tiến; mức nhiễu |
| 11 | nuclear norm; splitting method; stopping rule; threshold; power method | chuẩn hạt nhân; phương pháp tách; quy tắc dừng; ngưỡng; phương pháp lũy thừa |
| 11 | sharp change (from failure to success) | sự chuyển đột ngột |
| 12 | generic chaining; admissible sequence; γ₂ functional; growth condition | phương pháp xâu chuỗi tổng quát; dãy chấp nhận được; phiếm hàm γ₂; điều kiện tăng trưởng |
| 12 | majorizing measure; majorizing measure theorem | độ đo trội; định lý độ đo trội |
| 12 | matrix deviation inequality; Bernoulli process; selector process | bất đẳng thức độ lệch của ma trận; quá trình Bernoulli; quá trình chọn |
| 12 | part, piece, rest (of a partition step); greedy cut; long run, short run | phần, mảnh, phần còn lại; phép cắt tham lam; chặng dài, chặng ngắn |
| 12 | admissible sequence of partitions; branch, cell; weights | dãy phân hoạch chấp nhận được; nhánh, ô; bộ trọng số |
| 12 | $p$-small; cover time; convex hull | $p$-nhỏ; thời gian phủ; bao lồi |

### 5.33 Differential topology (G9)

These words were decided from the plan (docs/plan/70_g9.md), before the Vietnamese pages. They hold for the whole volume. The words of G3, G4, G5 and N10 stay, and so does the table of section 5.21. When a chapter makes a word a registry concept, the registry term rules.

Four words have no firm source: isotopy, link, reach and corrugation. They are marked below and wait for a native reader (#2560). The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| cobordism; cobordant; cobordism class; h-cobordism | cobordism; cobordant; lớp cobordism; h-cobordism, as in G5. đối bờ is only a coboundary, as in A10 and N16. The first use in the volume has one short explanation in Vietnamese |
| homotopy; isotopy; isotopic; ambient isotopy | đồng luân; phép đẳng luân; đẳng luân với nhau; phép đẳng luân của không gian bao quanh. No firm source for đẳng luân |
| diffeomorphic; homeomorphic; homotopy equivalent | vi phôi; đồng phôi; tương đương đồng luân. The three words and đẳng luân are never mixed |
| immersion; embedding; submersion | phép dìm; phép nhúng; phép ngập |
| transverse; transversality; general position; generic map | hoành; tính hoành; vị trí tổng quát; ánh xạ tổng quát |
| handle; $\lambda$-handle; handle of index $\lambda$; handlebody | quai; $\lambda$-quai; quai chỉ số $\lambda$; khối quai |
| core, cocore of a handle; attaching sphere; belt sphere | lõi, đối lõi của quai; mặt cầu dán; mặt cầu đai |
| handle slide; to cancel two handles; cancellation of handles | phép trượt quai; khử hai quai; phép khử quai |
| framing; framed submanifold; framed cobordism | khung pháp; đa tạp con có khung pháp; cobordism có khung pháp |
| link (of circles); framed link; linking number; linking matrix | vòng móc; vòng móc có khung pháp; số móc nối, as in G4 and G5; ma trận móc nối. No firm source for vòng móc |
| collar of the boundary | vành cổ của biên, as in G5 |
| surgery; trace of a surgery | phẫu thuật; vết của phẫu thuật |
| plumbing | phép dán ống, as in G4 |
| twisted sphere; exotic sphere; homotopy sphere | mặt cầu xoắn; mặt cầu lạ; mặt cầu đồng luân |
| eversion of the sphere; to turn inside out | phép lộn mặt cầu; lộn mặt trong ra ngoài |
| regular homotopy; turning number of a plane curve | đồng luân chính quy; chỉ số quay, as in G3 |
| corrugation; crease | phép tạo nếp gợn; nếp gãy. No firm source for phép tạo nếp gợn |
| ample relation | quan hệ dồi dào, as bó khả nghịch dồi dào in G13; the meaning is another one, and Chapter 11 defines it |
| reach of a submanifold; bottleneck | tầm với của đa tạp con; chỗ thắt. No firm source for tầm với |
| critical point; index; signature (of a form) | điểm tới hạn; chỉ số; ký số |
| cusp; fold; corner of a manifold | điểm lùi; nếp gấp; góc |
| sublevel set; level set; flow line | tập mức dưới; tập mức; đường dòng |
| double of a manifold; double point | đa tạp nhân đôi; điểm kép |
| closed manifold; open manifold; closed submanifold | đa tạp đóng (compact, no boundary); đa tạp mở; đa tạp con đóng (closed as a subset) |
| loop; mean of a loop | vòng; trung bình của vòng |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | Morse's decomposition lemma; Morse-Sard theorem; closed Whitney embedding | bổ đề phân tách của Morse; định lý Morse-Sard; phép nhúng Whitney đóng |
| 2 | Whitney approximation theorem | định lý xấp xỉ Whitney |
| 2 | transversality homotopy theorem; transversality extension theorem | định lý đồng luân về tính hoành; định lý mở rộng về tính hoành |
| 2 | strong $C^1$ topology; stable class of maps | tôpô $C^1$ mạnh; lớp ánh xạ ổn định |
| 2 | jet of a map; jet transversality theorem; fold point; cusp point | jet của ánh xạ; định lý hoành cho jet; điểm gấp; điểm lùi |
| 3 | intersection number modulo 2; winding number modulo 2 | số giao modulo 2; số vòng quấn modulo 2 |
| 3 | one-sided curve; separation theorem for hypersurfaces | đường cong một phía; định lý tách cho siêu mặt |
| 4 | preimage orientation; oriented intersection number; Hopf degree theorem | định hướng nghịch ảnh; số giao định hướng; định lý Hopf về bậc |
| 4 | index of an isolated zero; Poincaré-Hopf theorem for manifolds | chỉ số của không điểm cô lập; định lý Poincaré-Hopf cho đa tạp |
| 4 | Thom form; Euler number of a vector bundle; dual form of a submanifold | dạng Thom; số Euler của phân thớ vectơ; dạng đối ngẫu của đa tạp con |
| 4 | Lefschetz fixed point formula; linking number; Gauss linking integral | công thức điểm bất động Lefschetz; số móc nối; tích phân móc nối Gauss |
| 5 | isotopy of embeddings; ambient isotopy; isotopy extension theorem | phép đẳng luân của các phép nhúng; phép đẳng luân của không gian bao quanh; định lý mở rộng đẳng luân |
| 5 | collar of the boundary; disc theorem; gluing along the boundary | vành cổ của biên; định lý đĩa; phép dán theo biên |
| 5 | connected sum of smooth manifolds; double of a manifold | tổng liên thông của các đa tạp trơn; đa tạp nhân đôi |
| 5 | Ehresmann's fibration theorem; reach of a submanifold | định lý phân thớ Ehresmann; tầm với của đa tạp con |
| 6 | nondegenerate critical point; index of a critical point; Morse lemma | điểm tới hạn không suy biến; chỉ số của điểm tới hạn; bổ đề Morse |
| 6 | gradient-like vector field; descending disc; ascending disc | trường vectơ kiểu gradient; đĩa đi xuống; đĩa đi lên |
| 6 | sublevel manifold; Reeb's sphere theorem; Morse inequalities | đa tạp mức dưới; định lý mặt cầu Reeb; bất đẳng thức Morse |
| 6 | perfect Morse function; Andreotti-Frankel theorem; discrete gradient | hàm Morse hoàn hảo; định lý Andreotti-Frankel; gradient rời rạc |
| 7 | handle of index $\lambda$; attaching sphere; belt sphere | quai chỉ số $\lambda$; mặt cầu dán; mặt cầu đai |
| 7 | framing of an attaching sphere; handle decomposition; handle slide | khung pháp của mặt cầu dán; phân tích quai; phép trượt quai |
| 7 | handle chain complex; Heegaard splitting | phức xích quai; phép tách Heegaard |
| 7 | surgery on a sphere; trace of a surgery | phẫu thuật trên một mặt cầu; vết của phẫu thuật |
| 8 | cobordism; cobordism group; cobordism ring | cobordism; nhóm cobordism; vành cobordism |
| 8 | framed submanifold; framed cobordism | đa tạp con có khung pháp; cobordism có khung pháp |
| 8 | Pontryagin-Thom construction; Thom space; signature of a manifold | phép dựng Pontryagin-Thom; không gian Thom; ký số của đa tạp |
| 9 | h-cobordism; h-cobordism theorem; cancellation of handles | h-cobordism; định lý h-cobordism; phép khử quai |
| 9 | Whitney disc; Whitney trick | đĩa Whitney; thủ thuật Whitney |
| 9 | generalized Poincaré conjecture; homotopy sphere | giả thuyết Poincaré tổng quát; mặt cầu đồng luân |
| 9 | to trade a 1-handle for a 3-handle; to cancel (two handles) | đổi một 1-quai lấy một 3-quai; khử lẫn nhau |
| 9 | lens (between two arcs); sheet; flow line | hình thấu kính; tờ; đường dòng |
| 9 | homology sphere; contractible; star-shaped | mặt cầu đồng điều; co rút được; có hình sao |
| 9 | obstruction; torsion of an h-cobordism; Whitehead group; group ring | vật cản, as in G4; độ xoắn; nhóm Whitehead; vành nhóm |
| 9 | s-cobordism theorem; elementary matrix; change of basis | định lý s-cobordism; ma trận sơ cấp; phép đổi cơ sở |
| 10 | exotic sphere; Milnor's sphere bundle; Milnor's invariant | mặt cầu lạ; phân thớ mặt cầu của Milnor; bất biến Milnor |
| 10 | plumbing; group of homotopy spheres; twisted sphere | phép dán ống; nhóm các mặt cầu đồng luân; mặt cầu xoắn |
| 10 | standard sphere; homotopy 7-sphere; homology 7-sphere | mặt cầu chuẩn tắc; mặt cầu đồng luân 7 chiều; mặt cầu đồng điều 7 chiều |
| 10 | grid of coordinates; corner (of a coordinate line) | lưới tọa độ; điểm gãy |
| 10 | power map; imaginary quaternion; quaternionic projective plane | ánh xạ lũy thừa; quaternion thuần ảo; mặt phẳng xạ ảnh quaternion |
| 10 | clutching map; tautological bundle | hàm dán; phân thớ tự nhiên, both as in G4 |
| 10 | to plumb along a graph; arm (of a graph); chain | dán ống theo một đồ thị; nhánh; đồ thị đường đi |
| 10 | leading principal minors | các định thức con chính ở góc trên bên trái |
| 10 | to close a manifold with a disc; extension by zero | đóng đa tạp bằng một đĩa; mở rộng bằng số 0 |
| 10 | up to h-cobordism; up to isotopy | sai khác một h-cobordism; sai khác một phép đẳng luân |
| 10 | sectional curvature; bi-invariant metric | độ cong thiết diện; mêtric song bất biến |
| 11 | regular homotopy; Whitney-Graustein theorem; Smale-Hirsch theorem | đồng luân chính quy; định lý Whitney-Graustein; định lý Smale-Hirsch |
| 11 | formal immersion; partial differential relation; h-principle | phép dìm hình thức; quan hệ đạo hàm riêng; nguyên lý h |
| 11 | ample relation; convex integration; sphere eversion | quan hệ dồi dào; tích phân lồi, as in G3; phép lộn mặt cầu |
| 11 | formal solution; holonomic; base map; short map, strictly short map | nghiệm hình thức; holonomic; ánh xạ nền; ánh xạ rút ngắn, ánh xạ rút ngắn ngặt |
| 11 | weak homotopy equivalence; convex hull; density of a loop | tương đương đồng luân yếu; bao lồi; mật độ của vòng |
| 11 | closed polygon; base point; quadruple point; singular value | đường gấp khúc đóng; điểm gốc; điểm bội bốn; giá trị kỳ dị |
| 11 | Boy's surface; surface of revolution; stage; unwinding | mặt Boy; mặt tròn xoay; giai đoạn; tháo xoắn |

Words of the running text:

| English | Vietnamese |
|---|---|
| push (a small push); to move off; to stay fixed | phép đẩy nhẹ; đẩy ra khỏi; giữ cố định |
| self-intersection; double curve; triple point | tự giao; đường cong kép; điểm bội ba |
| tube; disc bundle; sphere bundle; zero section | ống; phân thớ đĩa; phân thớ mặt cầu; lát cắt không |
| meridian, parallel of a torus; Möbius band; pair of pants | kinh tuyến, vĩ tuyến; dải Möbius; chiếc quần |
| upside down; cylinder; product structure | lật ngược; hình trụ; cấu trúc tích |
| boundary connected sum; dual decomposition | tổng liên thông theo biên; phân tích đối ngẫu |
| knot; trivial knot; trefoil; crossing | nút; nút tầm thường; nút ba lá; điểm bắt chéo |
| Thom class; Euler class; Pontryagin class; characteristic number | lớp Thom; lớp Euler; lớp Pontryagin; số đặc trưng |
| parallelizable; stably parallelizable; orientable | khả song; khả song ổn định; định hướng được |
| intersection form; unimodular form; Smith normal form | dạng giao; dạng unimodular; dạng chuẩn Smith |
| formal solution; true solution; flexible | nghiệm hình thức; nghiệm thực sự; mềm dẻo |
| residual set; measure zero; Cantor set | tập phần dư, as in N3; độ đo không; tập Cantor |
| ray test; triangle mesh; interval test; certificate | phép thử bằng tia; lưới tam giác; phép thử bằng khoảng; chứng chỉ |
| ham sandwich theorem; Borsuk-Ulam theorem | định lý bánh mì kẹp thịt; định lý Borsuk-Ulam, as in G5 |
| link of a singularity; Brieskorn sphere | giao của siêu mặt với một mặt cầu nhỏ quanh điểm kỳ dị; mặt cầu Brieskorn |

### 5.34 Extremal combinatorics (D7)

These words were decided from the plan (docs/plan/72_d7.md) and compared with the front and back matter of D7, with the registry and with the pages of D3 and D4. They hold for the whole volume. The words of D1, D3, D4, A1, P1, P3, P5 and P8 stay, and so does the table of section 5.21. When a chapter makes a word a registry concept, the registry term rules.

These words have no firm source and wait for a native reader (#2560): cap set, forcing graph, slice rank, cascade representation, colexicographic order, codegree, degree majorization, link, Oddtown and norm graph (đồ thị chuẩn can be read as a standard graph). The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| extremal; extremal graph; near-extremal; nearly attains the bound | cực trị; đồ thị cực trị; gần cực trị; gần đạt cận. The extremal principle of D1 keeps its name, nguyên lý cực hạn |
| stable; stability; stability theorem | ổn định; tính ổn định; định lý ổn định. Tập ổn định is not used; an independent set is tập độc lập |
| maximal; maximum (of a size) | tối đại, not contained in a larger one; lớn nhất. So họ giao nhau tối đại, and bậc lớn nhất, bậc nhỏ nhất as in D3 and D4. Cực đại is not used for maximal |
| $H$-free | không chứa $H$, as in D3 |
| bound (noun); to bound; tight, sharp; strict | cận; chặn, as in chặn kích thước của một họ; chặt; ngặt. Bounded stays bị chặn |
| order of growth; order of a graph; degree | cấp, as in cấp $n^{3/2}$; số đỉnh; bậc |
| blow-up; to blow up; balanced blow-up | đồ thị thổi phồng; thổi phồng; đồ thị thổi phồng cân bằng. Phép nổ is the blow-up of G6 |
| dense; sparse; densest part | dày; thưa; phần dày nhất, for graphs and for sets of integers. Trù mật is the dense set of topology, and in Chapter 11 a set of graphons can be trù mật |
| regular graph; ε-regular pair; regular partition; uniform hypergraph | đồ thị chính quy bậc $k$, always with the degree; cặp ε-chính quy; phân hoạch chính quy; siêu đồ thị $k$-đều. A pair that fails is cặp không chính quy |
| equitable partition; balanced (coloring, complete $r$-partite graph) | phân hoạch cân bằng, all parts of equal size up to 1; cân bằng. Not phân hoạch đều, because đều is uniform. Đồ thị cân bằng of D4 is another notion and always has the noun đồ thị |
| quasirandom; pseudorandom; random | tựa ngẫu nhiên; giả ngẫu nhiên; ngẫu nhiên |
| energy (of a partition); energy increment | năng lượng; sự tăng năng lượng |
| refinement; to refine; common refinement | phân hoạch mịn hơn; làm mịn; phân hoạch mịn chung |
| part (of a partition, of a multipartite graph); side (of a bipartite graph) | phần; phía |
| common neighbor; codegree; maximum codegree | đỉnh kề chung, as in D3 and D4; bậc chung, the number of common neighbors or of edges that contain a given set; bậc chung lớn nhất. Not đối bậc, because đối- is the prefix co- of a dual notion |
| half graph | đồ thị nửa, with the English in brackets at the first use. Nửa đồ thị would be one half of a graph |
| color-critical graph; critical edge | đồ thị có cạnh tới hạn; cạnh tới hạn, an edge whose removal lowers the chromatic number. One such edge is enough, so đồ thị tới hạn of D3 is another notion |
| set system; family; ground set | hệ tập, as in D4; họ, as in họ các tập con; tập nền |
| spread family; $\tau$-spread; spread measure | họ trải; $\tau$-trải; độ đo trải, as in D4. The spread of data is độ phân tán |
| shadow | bóng, always bóng của một họ or các bóng, never bóng của họ, which can be read as "their shadow". An open ball is hình cầu mở here, so bóng has one meaning in D7 |
| shifting, shift; compression; down-shift | phép dịch, only for this; phép nén, the general notion; phép dịch xuống. Phép tịnh tiến is a translation of a group. The shift operator of other volumes is toán tử dịch or phép dịch, and D7 has none |
| trace (of a family on a set); trace (of a matrix) | vết của một họ trên một tập; vết của ma trận |
| to shatter; shattered set | tách hoàn toàn; tập bị tách hoàn toàn, as in P8 |
| link (of a vertex); link section | đồ thị liên kết, siêu đồ thị liên kết or họ liên kết, always with the noun; mục liên kết |
| sunflower; petal; kernel (of a sunflower) | hoa hướng dương; cánh hoa; lõi, as in D4. Hạt nhân is the kernel of a map |
| chain; antichain; decomposition | xích; phản xích; phân tích, the word of D3 (phân tích tai, phân tích chu trình) |
| tree decomposition | phân tích cây, as in D3. Phân rã is a splitting field, a disintegration of a measure and radioactive decay |
| colexicographic order, colex order | thứ tự đối từ điển, in prose also thứ tự colex. Thứ tự từ điển ngược would clash with the graded reverse lexicographic order of A7 |
| cascade representation | biểu diễn thác, glossed once: a sum of binomial coefficients with falling upper entries |
| jump (of densities); jump (of a function) | điểm nhảy, as in $\alpha$ là một điểm nhảy của các siêu đồ thị $k$-đều; bước nhảy |
| cap set; exponent | tập mũ; số mũ. Never shorten either to mũ. The spherical cap is chỏm cầu |
| slice rank; tensor rank; cut | hạng lát, and lát for a slice of a tensor; hạng tensor; lát cắt. Hạng lát cắt would clash with the cut norm |
| Combinatorial Nullstellensatz | Nullstellensatz tổ hợp, the word of the front matter. Định lý không điểm tổ hợp is a second form, for links, as for Hilbert's theorem in A7 |
| Oddtown; Eventown; club | thị trấn lẻ; thị trấn chẵn, each with the English in brackets at the first use; câu lạc bộ |
| flag; type; $\sigma$-flag; root (of a flag) | cờ; kiểu; cờ kiểu $\sigma$; đỉnh gốc. The flag of A and G is cờ of subspaces; D7 has none, so cờ alone is a graph flag after its definition |
| flag algebra; averaging operator; unlabeled | đại số cờ; toán tử lấy trung bình; không gán nhãn |
| semidefinite method; semidefinite program; certificate | phương pháp nửa xác định; bài toán quy hoạch nửa xác định; chứng chỉ |
| graphon; graph limit; cut norm; cut distance | graphon; giới hạn đồ thị; chuẩn lát cắt; khoảng cách lát cắt |
| forcing graph; to force | đồ thị cưỡng bức; buộc. The forcing of F3 is phương pháp cưỡng bức, and dạng cưỡng bức is a coercive form in N7; neither occurs in D7. Glossed once: its density forces the graph to be quasirandom |
| exchangeable array | mảng hoán đổi được, the word of P1 and P3. The definition says that phân phối không đổi khi hoán vị các chỉ số |
| diagonal Ramsey number | số Ramsey đường chéo $R(k, k)$, as in hàm tử đường chéo and cấu xạ đường chéo. Chéo alone can be read as crossing |
| container; fingerprint | container, glossed once as hộp chứa; dấu vân tay của tập độc lập, and dấu vân tay alone after the definition. The bare word is the registry term of D12, for the fingerprint of a string |
| 2-density; densest subgraph | 2-mật độ; đồ thị con dày nhất |
| claim (of a preprint); claim (inside a proof); stated without proof | tuyên bố; khẳng định; được phát biểu mà không chứng minh |
| preprint; refereed; referee | bản thảo, as in D5; được bình duyệt, as in D4; người phản biện. So bản thảo chưa được bình duyệt |
| monochromatic; multiplicity (of an eigenvalue); eigenvalue | đơn sắc; bội; trị riêng |
| conjecture; restriction; factor | giả thuyết; thu hẹp; nhân tử |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | stability theorem; Andrásfai-Erdős-Sós theorem | định lý ổn định; định lý Andrásfai-Erdős-Sós |
| 1 | degree majorization; edit distance of graphs; supersaturation of cliques | tính trội về bậc; khoảng cách chỉnh sửa của đồ thị; siêu bão hòa clique |
| 2 | Erdős-Stone theorem; supersaturation | định lý Erdős-Stone; siêu bão hòa |
| 2 | Turán density of a hypergraph; complete $k$-partite hypergraph; jump | mật độ Turán của siêu đồ thị; siêu đồ thị $k$-phần đầy đủ; điểm nhảy |
| 3 | Zarankiewicz function; Kővári-Sós-Turán theorem | hàm Zarankiewicz; định lý Kővári-Sós-Turán |
| 3 | norm graph; theta graph; unit distance graph | đồ thị chuẩn; đồ thị theta; đồ thị khoảng cách đơn vị |
| 4 | edge density; ε-regular pair; energy of a partition | mật độ cạnh; cặp ε-chính quy; năng lượng của phân hoạch |
| 4 | equitable partition; regular partition; reduced graph | phân hoạch cân bằng; phân hoạch chính quy; đồ thị rút gọn |
| 4 | Szemerédi's regularity lemma; weak regularity lemma | bổ đề chính quy Szemerédi; bổ đề chính quy yếu |
| 4 | half graph; quasirandom graph | đồ thị nửa; đồ thị tựa ngẫu nhiên |
| 5 | counting lemma; embedding lemma; triangle removal lemma; graph removal lemma | bổ đề đếm; bổ đề nhúng; bổ đề xóa bỏ tam giác; bổ đề xóa bỏ đồ thị |
| 5 | Ruzsa-Szemerédi theorem; corners theorem | định lý Ruzsa-Szemerédi; định lý về các góc |
| 5 | color-critical graph; property testing | đồ thị có cạnh tới hạn; kiểm tra tính chất |
| 6 | Sperner family; Sperner's theorem; LYM inequality | họ Sperner; định lý Sperner; bất đẳng thức LYM |
| 6 | symmetric chain decomposition; intersecting family; Erdős-Ko-Rado theorem | phân tích thành xích đối xứng; họ giao nhau; định lý Erdős-Ko-Rado |
| 6 | compression; shadow; colexicographic order | phép nén; bóng; thứ tự đối từ điển |
| 6 | cascade representation; Kruskal-Katona theorem | biểu diễn thác; định lý Kruskal-Katona |
| 7 | delta-system method | phương pháp hệ delta |
| 7 | union-closed family; union-closed sets conjecture | họ đóng với phép hợp; giả thuyết về họ đóng với phép hợp |
| 8 | Oddtown; nonuniform Fisher inequality; Graham-Pollak theorem | thị trấn lẻ; bất đẳng thức Fisher không đều; định lý Graham-Pollak |
| 8 | two-distance set; Ray-Chaudhuri-Wilson theorem; Frankl-Wilson theorem | tập hai khoảng cách; định lý Ray-Chaudhuri-Wilson; định lý Frankl-Wilson |
| 8 | Borsuk's problem; skew set-pairs theorem; weakly saturated graph | bài toán Borsuk; định lý cặp tập lệch; đồ thị bão hòa yếu |
| 8 | town rule; incidence vector; inclusion matrix | luật của thị trấn, and điều kiện for any other condition; vectơ liên thuộc; ma trận bao hàm |
| 8 | biclique; clique; star; piece (of a set that is cut) | biclique; clique; hình sao; mảnh |
| 8 | half set; sign vector; skew set pairs; general position | tập nửa, a set of half the size; vectơ dấu; các cặp tập lệch; vị trí tổng quát |
| 9 | Combinatorial Nullstellensatz; cap set | Nullstellensatz tổ hợp; tập mũ |
| 9 | slice rank; Croot-Lev-Pach lemma | hạng lát; bổ đề Croot-Lev-Pach |
| 9 | zero, common zero, zero set (of polynomials); total degree; grid; power series | nghiệm, nghiệm chung, tập nghiệm; bậc toàn phần; lưới; chuỗi lũy thừa |
| 9 | support; weight; layer; diagonal function; rate (of a construction) | giá; trọng số; tầng; hàm đường chéo; tốc độ |
| 9 | complete cap; tri-colored sum-free set; parallel class; supremum | tập mũ đầy đủ; tập không chứa tổng ba màu; lớp; cận trên đúng |
| 9 | card, deck, feature, filling (of the game); record; free point; machine word | lá bài, bộ bài, đặc điểm, kiểu tô; kỷ lục; điểm tự do; từ máy |
| 10 | flag algebra; flag of a type; flag density | đại số cờ; cờ của một kiểu; mật độ cờ |
| 10 | positive homomorphism; semidefinite method; Goodman's theorem | đồng cấu dương; phương pháp nửa xác định; định lý Goodman |
| 10 | size (of a flag, of a type); nonroot; missing edge; marked vertex | cỡ; đỉnh không phải đỉnh gốc; cạnh thiếu; đỉnh được đánh dấu |
| 10 | average (of a flag); mean (of a random number); chain rule (for flags) | trung bình, lấy trung bình; giá trị trung bình; quy tắc dây chuyền |
| 10 | target (of a certificate); dual problem; floating numbers; chord; arc (of a curve) | mục tiêu; bài toán đối ngẫu; số dấu phẩy động; dây cung; cung |
| 11 | graphon; homomorphism density; $W$-random graph | graphon; mật độ đồng cấu; đồ thị $W$-ngẫu nhiên |
| 11 | cut norm; cut distance | chuẩn lát cắt; khoảng cách lát cắt |
| 11 | Sidorenko property; Sidorenko's conjecture; forcing graph | tính chất Sidorenko; giả thuyết Sidorenko; đồ thị cưỡng bức |
| 11 | half graph; folded half graph; growing graph; binomial random graph | đồ thị nửa; đồ thị nửa gấp lại; đồ thị lớn dần; đồ thị ngẫu nhiên nhị thức |
| 11 | submartingale; exchangeable array; infimum; fractional part | martingale dưới; mảng hoán đổi được; cận dưới đúng; phần lẻ |
| 11 | walk, closed walk; subdivision of the edges; forcing conjecture; divisibility condition | hành trình, hành trình đóng; chia nhỏ các cạnh; giả thuyết cưỡng bức; điều kiện chia hết |
| 12 | independent set of a hypergraph; maximum codegree | tập độc lập của siêu đồ thị; bậc chung lớn nhất |
| 12 | container; fingerprint of an independent set; hypergraph container lemma | container; dấu vân tay của tập độc lập; bổ đề container cho siêu đồ thị |
| 12 | 2-density; random Turán theorem | 2-mật độ; định lý Turán cho đồ thị ngẫu nhiên |
| 12 | codegree; full set; open vertex; round (of the algorithm) | bậc chung; tập đầy; đỉnh còn mở; vòng |
| 12 | $t$-near to bipartite; list chromatic number; $k$-term progression | $t$-gần đồ thị hai phía; số màu theo danh sách; cấp số cộng $k$ số hạng |

Words of the running text:

| English | Vietnamese |
|---|---|
| tight cycle; wheel, rim; pentagon; octahedron | chu trình chặt; bánh xe, vành; ngũ giác; bát diện |
| incidence matrix; polarity graph; projective plane | ma trận liên thuộc; đồ thị cực, the registry word, never shortened to cực; mặt phẳng xạ ảnh |
| tower of twos; step function; exponent | tháp các số 2; hàm bậc thang; số mũ |
| witness; tester; hereditary property | nhân chứng; phép kiểm tra; tính chất di truyền |
| corner; corner-free set; progression-free set | góc; tập không chứa góc; tập không chứa cấp số cộng |
| up-set; down-set; increasing family; decreasing family | tập trên; tập dưới, the registry words of D4; họ tăng; họ giảm |
| star (all members contain one point) | hình sao |
| edge isoperimetric inequality; cube | bất đẳng thức đẳng chu theo cạnh; hình lập phương $Q_n$, as in D4; the registry term for the graph is đồ thị siêu lập phương |
| set-pairs inequality; ratio bound | bất đẳng thức cặp tập; cận tỉ số |
| affine line; hyperplane | đường thẳng afin; siêu phẳng |
| sum of squares; rounding (to rational numbers) | tổng bình phương; làm tròn |
| sampling; sample | việc lấy mẫu; mẫu |
| sum-free set; entropy; martingale | tập không chứa tổng, as in D1; entropy; martingale |
| delta-system; block family; spread parameter | hệ delta; họ khối; tham số trải |
| conditional entropy of $X$ given $Y$; chain rule (of entropy) | entropy có điều kiện của $X$ khi biết $Y$; quy tắc dây chuyền, as in N16 |

### 5.35 Geometric measure theory (N20)

These words were decided from the plan (docs/plan/73_n20.md) and compared with the front and back matter of N20, with the registry and with the pages of N6, N7, N11 and G4. They hold for the whole volume. The words of N3, N6, N7, N9, N11, A2 and G4 stay. When a chapter makes a word a registry concept, the registry term rules.

These words have no firm source and wait for a native reader (#2560): current, comass, tilt excess, calibration, sub-calibration, blow-up at a point, purely unrectifiable, isodiametric, coarea, essential boundary and beta number. The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| rectifiable; $m$-rectifiable; rectifiability | khả trường, the registry word for a curve, now for a set of any whole dimension; $m$-khả trường; tính khả trường. Chapter 4 says at the definition that the word does not speak of length only |
| purely unrectifiable | thuần túy không khả trường |
| current; integral current; normal current; rectifiable current | dòng, from the French courant; dòng nguyên; dòng chuẩn tắc; dòng khả trường. Never dòng điện, and dòng alone for a flow does not occur in N20 |
| varifold; weight of a varifold | varifold, as in English; độ đo trọng lượng |
| mass; point mass; to lose mass | khối lượng; khối lượng điểm; mất khối lượng |
| comass; $m$-vector; simple $m$-vector | đối khối lượng; $m$-vectơ; $m$-vectơ đơn |
| flat norm; flat convergence | chuẩn phẳng; hội tụ phẳng. The cut norm of D7 is chuẩn lát cắt |
| slice (of a current); slicing | lát cắt của dòng; phép cắt lát |
| density (of a measure, of a set at a point); upper, lower density | mật độ; mật độ trên, mật độ dưới |
| perimeter; relative perimeter; set of finite perimeter | chu vi, the registry word of the school volumes, in every dimension; chu vi trong $U$; tập có chu vi hữu hạn |
| reduced boundary; essential boundary; topological boundary | biên rút gọn; biên cốt yếu; biên tôpô |
| boundary (of a set, of a current) | biên for both; biên của dòng when both occur |
| blow-up (at a point) | phép phóng to, glossed once with blow-up. Phép nổ is the blow-up of G6, đồ thị thổi phồng is the blow-up of D7, and bùng nổ is the blow-up of N11 and N22 in finite time |
| blow-up cone; tangent cone; tangent measure | nón phóng to; nón tiếp xúc; độ đo tiếp xúc |
| approximate tangent plane | mặt phẳng tiếp xúc xấp xỉ. Mặt phẳng is used in every dimension $m$, as English uses plane; siêu phẳng for $m = n - 1$ |
| scale; small scale; rescaled | tỉ lệ; tỉ lệ nhỏ; đổi tỉ lệ, as in N11 |
| minimizer; perimeter minimizer; mass-minimizing | tập cực tiểu hóa, dòng cực tiểu hóa or hàm cực tiểu hóa, always with the noun; tập cực tiểu hóa chu vi, as in N11; cực tiểu hóa khối lượng |
| minimal surface, minimal hypersurface; surface of least area | mặt cực tiểu, siêu mặt cực tiểu, with mean curvature 0; mặt có diện tích nhỏ nhất. The two are not the same, and the text keeps them apart |
| hypersurface; hypercone; cone; vertex (of a cone) | siêu mặt; siêu nón; nón, hình nón in prose; đỉnh |
| first variation; second variation; stationary; stable | biến phân bậc nhất; biến phân bậc hai, as in G8; dừng; ổn định |
| excess; tilt excess | độ dôi; độ dôi nghiêng. Độ lệch is a deviation in P and S |
| calibration; calibrated; sub-calibration | dạng định cỡ; được định cỡ; định cỡ dưới |
| regular point; singular point; singular set | điểm chính quy; điểm kỳ dị; tập kỳ dị |
| isoperimetric; isodiametric | đẳng chu; đẳng kính |
| area formula; coarea formula | công thức diện tích; công thức đối diện tích |
| level set; superlevel set | tập mức; tập trên mức |
| null set | tập có độ đo không, as in N6. Tập không is the short form and is not used in N20 |
| lower semicontinuous | nửa liên tục dưới, as in N7. Not bán liên tục dưới |
| torus; ball; disc; sphere | mặt xuyến; hình cầu; hình tròn; mặt cầu, in every dimension |
| saddle point; min-max | điểm yên ngựa; min-max |
| free boundary; obstacle; harmonic measure; analytic capacity; removable | biên tự do; vật cản; độ đo điều hòa; dung lượng giải tích; bỏ được |
| claim (of a preprint); preprint; stated without proof | tuyên bố; bản thảo; được phát biểu mà không chứng minh, as in D7 |
| Hausdorff content | dung tích Hausdorff, short dung tích, glossed once with content. Dung lượng is kept for capacity, as in dung lượng giải tích |
| upper semicontinuous | nửa liên tục trên, next to nửa liên tục dưới |
| Reuleaux triangle; cap of a disc; width in a direction | tam giác Reuleaux; hình viên phân; bề rộng theo một hướng |
| corner of a graph; corner of a cube, of a triangle | điểm góc; đỉnh |
| weak gradient | gradient yếu |
| slope | độ dốc of a graph or a piecewise linear function; hệ số góc of the line through two data points |
| area with multiplicity; upper integral; mean shadow | diện tích tính cả số bội; tích phân trên; bóng trung bình. The shadow of a set is bóng, its projection is hình chiếu |
| Jacobian (of a Lipschitz map); tangential derivative, tangential Jacobian | Jacobi; đạo hàm tiếp tuyến, Jacobi tiếp tuyến |
| continuum; closed walk; junction | continuum, as in English, set in italics at the first use; đường đi khép kín; điểm nối |
| $m$-regular (set); uniformly rectifiable | $m$-chính quy; khả trường đều. The word stands next to điểm chính quy and has another meaning, so the noun is always there |
| dyadic cube, square, interval; neighbor | hình lập phương, hình vuông, đoạn nhị phân; hình lập phương kề, đoạn kề |
| strip; tube; shell; net | dải; ống; vỏ cầu; mạng |
| quotient (of the mass of a ball and $(2r)^s$); ratio (of a similarity) | thương; tỉ số |
| $s$-uniform measure; one-sided measure; natural measure | độ đo $s$-đều; độ đo một phía; độ đo tự nhiên |
| light cone; sheet (of the cone) | nón ánh sáng; tầng, as in tầng trên, tầng dưới |
| load, full (of a dyadic cube); capacity of a cube | tải, đầy tải; dung lượng. Dung tích stays the Hausdorff content |
| exceptional direction | hướng ngoại lệ |
| outer normal; outer unit normal; mean normal | pháp tuyến ngoài; pháp tuyến đơn vị ngoài; pháp tuyến trung bình, always as vectors |
| strict convergence (of BV functions) | hội tụ ngặt |
| set of least perimeter; density bounds; bump (of a graph) | tập có chu vi nhỏ nhất; các cận mật độ; bướu |
| cusp; double cone; chord; interior angle; half-angle | điểm lùi; nón kép; dây cung; góc trong; nửa góc ở tâm |
| edge of a half-plane; edge (of a square, of a pixel) | bờ của nửa mặt phẳng; cạnh |
| pixel; neighbor of a pixel; data; admissible | điểm ảnh; điểm ảnh kề; dữ liệu; chấp nhận được |
| minimum cut; the smallest minimum cut; maximum flow; flow (in a network) | lát cắt cực tiểu; lát cắt cực tiểu nhỏ nhất, the smallest as a set; luồng cực đại; luồng. Lát cắt của dòng is the slice of a current |
| Caccioppoli set | tập Caccioppoli |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | spherical Hausdorff measure; Steiner symmetrization; isodiametric inequality | độ đo Hausdorff cầu; phép đối xứng hóa Steiner; bất đẳng thức đẳng kính |
| 1 | derivative of a measure; density of a measure | đạo hàm của độ đo; mật độ của độ đo |
| 1 | vector Radon measure; weak-star convergence of measures | độ đo Radon vectơ; hội tụ yếu-sao của các độ đo |
| 2 | Rademacher's theorem; Stepanov's theorem; Kirszbraun's theorem | định lý Rademacher; định lý Stepanov; định lý Kirszbraun |
| 2 | McShane extension; Whitney extension theorem; Whitney cubes; Lusin approximation | mở rộng McShane; định lý mở rộng Whitney; các hình lập phương Whitney; xấp xỉ Lusin |
| 3 | Jacobian of a Lipschitz map; area formula; coarea formula | Jacobi của một ánh xạ Lipschitz; công thức diện tích; công thức đối diện tích |
| 3 | Eilenberg's inequality; Cauchy's surface area formula | bất đẳng thức Eilenberg; công thức diện tích mặt của Cauchy |
| 4 | rectifiable set; approximate tangent plane; purely unrectifiable set | tập khả trường; mặt phẳng tiếp xúc xấp xỉ; tập thuần túy không khả trường |
| 4 | four-corner Cantor set; Besicovitch-Federer projection theorem | tập Cantor bốn góc; định lý phép chiếu Besicovitch-Federer |
| 4 | beta number; Gołąb's theorem | số beta; định lý Gołąb |
| 5 | tangent measure; uniformly distributed measure; Preiss's theorem | độ đo tiếp xúc; độ đo phân bố đều; định lý Preiss |
| 5 | Marstrand's density theorem; Marstrand's projection theorem | định lý mật độ Marstrand; định lý phép chiếu Marstrand |
| 5 | energy of a measure; Frostman's lemma; Furstenberg set | năng lượng của độ đo; bổ đề Frostman; tập Furstenberg |
| 6 | BV function on a domain; set of finite perimeter; relative isoperimetric inequality | hàm BV trên một miền; tập có chu vi hữu hạn; bất đẳng thức đẳng chu tương đối |
| 6 | reduced boundary; essential boundary; De Giorgi's structure theorem; Gauss-Green formula | biên rút gọn; biên cốt yếu; định lý cấu trúc De Giorgi; công thức Gauss-Green |
| 7 | sharp isoperimetric inequality; Knothe map; Wulff shape | bất đẳng thức đẳng chu với hằng số tốt nhất; ánh xạ Knothe; hình Wulff |
| 7 | Brunn-Minkowski inequality; Prékopa-Leindler inequality; Pólya-Szegő inequality | bất đẳng thức Brunn-Minkowski; bất đẳng thức Prékopa-Leindler; bất đẳng thức Pólya-Szegő |
| 7 | symmetric decreasing rearrangement | bản sắp xếp lại giảm đối xứng, next to bản sắp xếp lại giảm of N13 |
| 7 | Steiner symmetrization; layer-cake formula; triangular map; support function | phép đối xứng hóa Steiner; công thức bánh nhiều tầng; ánh xạ tam giác; hàm tựa |
| 7 | log-concave; case of equality; standard double bubble; honeycomb conjecture | log-lõm (log-concave); trường hợp dấu bằng; bong bóng kép chuẩn; giả thuyết tổ ong |
| 8 | comass; current; mass of a current; normal current; integral current | đối khối lượng; dòng; khối lượng của dòng; dòng chuẩn tắc; dòng nguyên |
| 8 | constancy theorem; slice of a current; flat norm | định lý hằng số; lát cắt của dòng; chuẩn phẳng |
| 8 | sheet; lid; tooth; tentacle; cone over a current; filling of a cycle | tấm; nắp; răng; xúc tu; nón trên một dòng; phần lấp của một chu trình |
| 8 | affine homotopy; proper on; simple unit m-vector; outer normal first | đồng luân affine; riêng trên; m-vectơ đơn có độ dài đơn vị; pháp tuyến ngoài đứng trước |
| 8 | price of a decomposition; gain of an arc; polyhedral chain; winding number | chi phí của một phân tích; lợi ích của một cung; xích đa diện; số vòng quấn |
| 9 | deformation theorem; Federer-Fleming compactness theorem; closure theorem | định lý biến dạng; định lý compact Federer-Fleming; định lý đóng |
| 9 | mass-minimizing current; calibration; calibrated current; Wirtinger's inequality for forms | dòng cực tiểu hóa khối lượng; dạng định cỡ; dòng được định cỡ; bất đẳng thức Wirtinger cho dạng |
| 9 | special Lagrangian; totally unimodular; nearest point map | Lagrange đặc biệt; hoàn toàn đơn modula; ánh xạ điểm gần nhất |
| 9 | m-skeleton, dual skeleton; grid chain; to dissolve; whole and real multiplicity | khung $m$ chiều, khung đối ngẫu; xích trên lưới; tan ra; số bội nguyên và số bội thực |
| 10 | varifold; rectifiable varifold; stationary varifold; first variation of a varifold | varifold; varifold khả trường; varifold dừng; biến phân bậc nhất của varifold |
| 10 | generalized mean curvature; monotonicity formula for area; tilt excess; Allard's regularity theorem | độ cong trung bình suy rộng; công thức đơn điệu cho diện tích; độ dôi nghiêng; định lý chính quy Allard |
| 10 | weight of a varifold; at rest, balance; outer conormal; edge of a varifold | độ đo trọng lượng; ở trạng thái cân bằng, sự cân bằng; đối pháp tuyến ngoài; bờ |
| 10 | tilt, height; decay of the excess; nearly flat; Lipschitz approximation, harmonic approximation | độ nghiêng, độ cao; sự giảm của độ dôi; gần phẳng; xấp xỉ Lipschitz, xấp xỉ điều hòa |
| 10 | triple point; star; network, node; zigzag; triangulated surface | điểm nối ba; hình sao; mạng, nút; đường răng cưa; mặt được chia tam giác |
| 11 | perimeter minimizer; almost minimizer; blow-up cone; minimizing cone | tập cực tiểu hóa chu vi; tập gần cực tiểu hóa; nón phóng to; nón cực tiểu hóa |
| 11 | epsilon-regularity theorem; Federer's dimension reduction; singular set of a minimizer | định lý chính quy epsilon; phép giảm số chiều Federer; tập kỳ dị của một tập cực tiểu hóa |
| 11 | competitor (of a minimizer); oriented excess; blow-down; wedge, prism | tập so sánh; độ dôi có định hướng; nón thu nhỏ; hình nêm, lăng trụ |
| 11 | cut through a corner, saving; repair; volume constraint, obstacle; surface of Scherk | nhát cắt qua một góc, phần tiết kiệm; phép sửa; ràng buộc thể tích, vật cản; mặt Scherk |
| 11 | one-sided and two-sided boundary point; density gap; frozen coefficients | điểm một phía và điểm hai phía; khe mật độ; hệ số đóng băng |
| 12 | second variation of area; stable minimal hypersurface; Simons' identity; Simons cone | biến phân bậc hai của diện tích; siêu mặt cực tiểu ổn định; đồng nhất thức Simons; nón Simons |
| 12 | sub-calibration; entire minimal graph; Bernstein problem | định cỡ dưới; đồ thị cực tiểu toàn cục; bài toán Bernstein |
| 12 | second fundamental form; principal curvature, principal direction; unit normal field | dạng cơ bản thứ hai; độ cong chính, phương chính; trường pháp tuyến đơn vị |
| 12 | equation of Codazzi; moving frame; conformal change | phương trình Codazzi; mục tiêu động; phép biến đổi bảo giác |
| 12 | stability inequality; stability test; test function; bump | bất đẳng thức ổn định; phép thử tính ổn định; hàm thử; bướu |
| 12 | quarter plane; profile; cost of a curve, price of a segment; catenoid | góc phần tư; biên dạng; chi phí của một đường cong, giá của một đoạn; mặt dây xích |
| 12 | singular minimizing cone; isolated singular point; sharp (dimension) | nón cực tiểu hóa kỳ dị; điểm kỳ dị cô lập; (số chiều) là tốt nhất |
| 12 | tangent cone; homology class; preprint, claim, refereed | nón tiếp xúc; lớp đồng điều; bản thảo, tuyên bố, được bình duyệt |
| 12 | reach (of a grid step); polygon (as a curve); pivot; tridiagonal; first eigenvalue | tầm với; đường gấp khúc; phần tử trụ; ba đường chéo; trị riêng đầu tiên |

Volumes named in the front and back matter: N33 Bài toán biên tự do; N34 Mặt cực tiểu và lý thuyết min-max; G44 Mặt cực tiểu và độ cong vô hướng; N46 Giải tích hình học tiệm cận; N52 Độ đo điều hòa và tính khả trường.

### 5.36 Forcing (F9)

These words were decided from the plan (docs/plan/74_f9.md) and compared with the front and back matter of F9, with the registry and with the pages of F2, F3, F7, N3 and G1. They hold for the whole volume. The words of those volumes stay. When a chapter makes a word a registry concept, the registry term rules.

These words have no firm source and wait for a native reader (#2560): forcing (kept as a noun), generic (kept), separative poset, nice name, collapsing poset, bounding number, dominating number, lightface class, zero sharp, critical point of an embedding, Martin's maximum and deep embedding. The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| forcing (the method, the subject); forcing poset; forcing theorem; product forcing; iterated forcing | forcing, kept as a noun: phương pháp forcing; poset forcing; định lý forcing; forcing tích; forcing lặp. The pages of F2 and F3 name the volume F9 Phương pháp forcing already, so the rows of sections 5.11 and 5.34 that have phương pháp cưỡng bức do not hold here |
| to force; forcing relation; $p \Vdash \varphi$; forced | cưỡng bức; quan hệ cưỡng bức; $p$ cưỡng bức $\varphi$; được cưỡng bức. This is the word of F7 for Kripke models. Buộc is the everyday verb and never means the relation |
| generic; generic filter; generic extension; $M$-generic | generic; bộ lọc generic; mở rộng generic; generic trên $M$. Điểm tổng quát is the generic point of A7, so tổng quát is not used here |
| condition; stronger; weaker; compatible; incompatible | điều kiện; mạnh hơn, which is $\le$; yếu hơn; tương thích; không tương thích |
| chain condition; countable chain condition, ccc; antichain | điều kiện xích; điều kiện xích đếm được, ccc; phản xích. In F9 two elements of a phản xích are không tương thích, which is more than không so sánh được of D7; the definition says so |
| dense (in a poset; in a space); open dense | trù mật; mở trù mật |
| poset; partial order | poset; thứ tự bộ phận, the word of the registry. D2 says tập sắp thứ tự for a poset, and that word stays there |
| model; ground model; transitive model; countable transitive model | mô hình; mô hình nền; mô hình bắc cầu; mô hình bắc cầu đếm được |
| inner model; inner model theory | mô hình trong; lý thuyết mô hình trong. In a list of volumes F16 is Bản số lớn và các mô hình trong |
| absolute; absoluteness; upward absolute, downward absolute | tuyệt đối; tính tuyệt đối; tuyệt đối đi lên, tuyệt đối đi xuống |
| relativization; relativized to $M$ | sự tương đối hóa; tương đối hóa về $M$ |
| constructible (in the sense of Gödel); constructible universe | xây dựng được; vũ trụ xây dựng được. The constructible sets of G7 are another notion, and Chapter 2 says so once. Kiến thiết is the word for constructive mathematics |
| definable; definable from ordinals | định nghĩa được; định nghĩa được từ số thứ tự |
| definable over $A$; with parameters; without parameters | định nghĩa được trên $A$; với tham số; không có tham số |
| a formula picks (a subset); a formula names (a set) | chọn ra; chỉ ra, or gọi tên when the name is a thing by itself (Section 2.8) |
| order of construction | bậc xây dựng, with the English in brackets the first time |
| hierarchy: cumulative; constructible | phân cấp tích lũy, the word of the registry; phân cấp xây dựng được. Phân tầng is not used |
| to reflect (a formula); reflection; reflection principle | phản chiếu; sự phản chiếu; nguyên lý phản chiếu |
| true in $M$; truth in $M$; relation of truth | đúng trong $M$; tính đúng trong $M$; quan hệ thỏa mãn |
| almost universal (class) | hầu như phổ dụng, with the English in brackets the first time |
| level (of $V$, of $L$, of a tree); rank; height | tầng, for all three; hạng; chiều cao |
| tree in set theory; branch; cofinal branch | cây trong lý thuyết tập hợp; nhánh; nhánh đồng cuối. Cây alone is the tree of set theory after the definition; it is not the tree of graph theory |
| condensation lemma | bổ đề cô đặc. Phép co stays the collapse of Mostowski |
| to collapse (a cardinal); collapsing poset; Lévy collapse | làm sụp; poset làm sụp bản số; phép sụp Lévy. Not co, because of phép co Mostowski |
| to preserve (cardinals, cofinalities); to add (a real) | bảo toàn; thêm |
| real, real number | số thực. When it is an element of $\omega^\omega$ or $2^\omega$ the text says which |
| new (set, real) | mới, never lạ |
| name; canonical name $\check{x}$; nice name; value of a name | tên; tên chính tắc; tên đẹp; giá trị của một tên |
| Boolean algebra; complete Boolean algebra; Boolean completion; Boolean value | đại số Boole; đại số Boole đầy đủ; bổ sung đầy đủ Boole; giá trị Boole |
| complete (Boolean algebra, metric space, theory); completeness theorem | đầy đủ; định lý đầy đủ |
| separative poset; separable space; separation axiom | poset phân tách; không gian khả li; tiên đề tách. Tách được is not used for posets |
| closed poset; distributive poset | poset κ-đóng; poset κ-phân phối |
| proper forcing; proper forcing axiom, PFA; proper class; proper map | forcing thích đáng, glossed once; tiên đề forcing thích đáng; lớp thực sự; ánh xạ riêng of G |
| iteration; two-step iteration; finite support iteration; support | phép lặp; phép lặp hai bước; phép lặp giá hữu hạn; giá |
| stage (of an iteration); step | giai đoạn; bước |
| Easton support; Easton function | giá Easton; hàm Easton |
| bounding number $\mathfrak{b}$; dominating number $\mathfrak{d}$ | số chặn; số trội. Tập thống trị is the dominating set of graphs, so thống trị is not used. A function dominates another one: trội hơn |
| cardinal characteristic of the continuum | đặc trưng bản số của continuum |
| Martin's axiom, MA; Martin's maximum | tiên đề Martin; cực đại Martin, with the English in brackets |
| measure (a κ-complete ultrafilter); measure (Lebesgue) | độ đo, with the noun siêu lọc near it the first time; độ đo Lebesgue |
| κ-complete ultrafilter; normal ultrafilter; normal space | siêu lọc κ-đầy đủ; siêu lọc chuẩn tắc; không gian chuẩn tắc |
| critical point (of an embedding) | điểm tới hạn. A critical point of a function has the same words, and the noun phép nhúng tells them apart |
| elementary embedding; elementary substructure | phép nhúng sơ cấp; cấu trúc con sơ cấp |
| zero sharp $0^\#$ | không thăng, with the sign beside it |
| large cardinal; inaccessible; measurable; supercompact | bản số lớn; không đạt tới được; đo được; siêu compact |
| property of Baire; Baire category theorem; Baire space $\omega^\omega$ | tính chất Baire; định lý phạm trù Baire; không gian Baire |
| meagre; residual (comeagre); nowhere dense; measure zero | gầy; phần dư, as in the registry; không đâu trù mật; độ đo không |
| perfect set; perfect set property | tập hoàn hảo; tính chất tập hoàn hảo |
| analytic set; analytic function | tập giải tích; hàm giải tích. The two have no link, and Chapter 11 says so once |
| boldface; lightface | chữ đậm; chữ mảnh |
| infinite game; winning strategy; determined; undetermined | trò chơi vô hạn; chiến lược thắng; xác định; không xác định. Where xác định can be read as "to determine", write trò chơi là xác định |
| consistent; consistency; independent; relative consistency | phi mâu thuẫn; tính phi mâu thuẫn; độc lập; tính phi mâu thuẫn tương đối |
| consistency strength | độ mạnh phi mâu thuẫn, the word of F7 |
| milestone (of the volume) | cột mốc |
| claim (of a preprint); claim (inside a proof); stated without proof | tuyên bố; khẳng định; được phát biểu mà không chứng minh |
| preprint; referee | bản thảo; người phản biện |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | relativization; absolute formula; Δ₀ formula of set theory | sự tương đối hóa; công thức tuyệt đối; công thức Δ₀ của lý thuyết tập hợp |
| 1 | countable transitive model; hereditary cardinality; inner model | mô hình bắc cầu đếm được; bản số di truyền; mô hình trong |
| 2 | definable power set; constructible universe; axiom of constructibility | tập lũy thừa định nghĩa được; vũ trụ xây dựng được; tiên đề về tính xây dựng được |
| 2 | relative constructibility; ordinal definable set; hereditarily ordinal definable set | tính xây dựng được tương đối; tập định nghĩa được từ số thứ tự; tập định nghĩa được di truyền từ số thứ tự |
| 3 | canonical well-order of L; condensation lemma; diamond principle | thứ tự tốt chính tắc của L; bổ đề cô đặc; nguyên lý kim cương |
| 3 | tree in set theory; Aronszajn tree | cây trong lý thuyết tập hợp; cây Aronszajn |
| 3 | Suslin line; Suslin tree; Suslin's hypothesis | đường thẳng Suslin; cây Suslin; giả thuyết Suslin |
| 4 | forcing poset; compatible conditions; dense subset of a poset | poset forcing; các điều kiện tương thích; tập con trù mật của poset |
| 4 | generic filter; Rasiowa-Sikorski lemma; separative poset | bộ lọc generic; bổ đề Rasiowa-Sikorski; poset phân tách |
| 4 | regular open set; complete Boolean algebra; Boolean completion | tập mở chính quy; đại số Boole đầy đủ; bổ sung đầy đủ Boole |
| 4 | dense embedding; weakly homogeneous poset | phép nhúng trù mật; poset thuần nhất yếu |
| 5 | name in forcing; canonical name; nice name; Boolean value | tên trong forcing; tên chính tắc; tên đẹp; giá trị Boole |
| 5 | generic extension; forcing relation; forcing theorem; maximum principle of forcing | mở rộng generic; quan hệ cưỡng bức; định lý forcing; nguyên lý cực đại của forcing |
| 6 | Δ-system; Δ-system lemma; countable chain condition | hệ Δ; bổ đề hệ Δ; điều kiện xích đếm được |
| 6 | independence of the continuum hypothesis; Cohen real; Cohen forcing | tính độc lập của giả thuyết continuum; số thực Cohen; forcing Cohen |
| 6 | symmetric submodel; hereditarily symmetric name; Dedekind-finite set | mô hình con đối xứng; tên đối xứng di truyền; tập hữu hạn Dedekind |
| 7 | κ-chain condition; κ-closed poset; κ-distributive poset | điều kiện κ-xích; poset κ-đóng; poset κ-phân phối |
| 7 | product forcing; Knaster property; collapsing poset | forcing tích; tính chất Knaster; poset làm sụp bản số |
| 7 | Lévy collapse; Kurepa tree; proper forcing | phép sụp Lévy; cây Kurepa; forcing thích đáng |
| 8 | continuum function; Easton function; Easton support | hàm continuum; hàm Easton; giá Easton |
| 8 | Easton's theorem; class forcing; singular cardinals hypothesis | định lý Easton; forcing bằng lớp; giả thuyết về bản số kỳ dị |
| 9 | Martin's axiom; almost disjoint family; two-step iteration | tiên đề Martin; họ hầu rời nhau; phép lặp hai bước |
| 9 | iterated forcing; finite support iteration | forcing lặp; phép lặp giá hữu hạn |
| 9 | cardinal characteristic of the continuum; bounding number; dominating number | đặc trưng bản số của continuum; số chặn; số trội |
| 9 | proper forcing axiom; Martin's maximum; Whitehead group | tiên đề forcing thích đáng; cực đại Martin; nhóm Whitehead |
| 10 | measurable cardinal; κ-complete ultrafilter; normal ultrafilter | bản số đo được; siêu lọc κ-đầy đủ; siêu lọc chuẩn tắc |
| 10 | ultrapower of the universe; elementary embedding of the universe; critical point of an elementary embedding | siêu lũy thừa của vũ trụ; phép nhúng sơ cấp của vũ trụ; điểm tới hạn của phép nhúng sơ cấp |
| 10 | zero sharp; Woodin cardinal; supercompact cardinal | không thăng; bản số Woodin; bản số siêu compact |
| 11 | Borel hierarchy; analytic set; projective set; lightface class | phân cấp Borel; tập giải tích; tập xạ ảnh; lớp chữ mảnh |
| 11 | Suslin's theorem; property of Baire; perfect set property; Shoenfield absoluteness | định lý Suslin; tính chất Baire; tính chất tập hoàn hảo; tính tuyệt đối Shoenfield |
| 11 | infinite game; winning strategy; determined game | trò chơi vô hạn; chiến lược thắng; trò chơi xác định |
| 11 | Gale-Stewart theorem; axiom of determinacy; Banach-Mazur game | định lý Gale-Stewart; tiên đề xác định; trò chơi Banach-Mazur |
| 12 | deep embedding; Boolean-valued model; sets as trees | phép nhúng sâu; mô hình giá trị Boole; tập hợp như cây |

Words of the running text:

| English | Vietnamese |
|---|---|
| universe; class; proper class | vũ trụ; lớp; lớp thực sự |
| ordinal; limit ordinal; successor ordinal; cofinality | số thứ tự; số thứ tự giới hạn; số thứ tự kế tiếp; độ đồng cuối |
| regular cardinal; singular cardinal; inaccessible cardinal | bản số chính quy; bản số kỳ dị; bản số không đạt tới được |
| club set; stationary set; Fodor's lemma | tập club; tập dừng; bổ đề Fodor |
| transitive closure; well-founded; extensional | bao đóng bắc cầu; bị chặn dưới tốt; ngoại diên, có tính ngoại diên, as in F3 |
| Mostowski collapse; reflection principle; cumulative hierarchy | phép co Mostowski; nguyên lý phản chiếu; phân cấp tích lũy |
| finite partial function | hàm bộ phận hữu hạn |
| upward closed; to extend (a condition); to decide (a formula) | đóng lên trên; mở rộng; quyết định |
| ultrapower; Łoś's theorem | siêu lũy thừa; định lý Łoś |
| predecessors (in a well-founded relation) | các phần tử đứng trước |
| hereditarily finite set | tập hữu hạn di truyền |
| arithmetical set; sentence of arithmetic; Gödel number; standard model | tập số học; câu của số học; số Gödel; mô hình chuẩn của số học |
| code (of a formula); assignment; connective; conjunction; disjunction | mã; phép gán; phép nối; hội; tuyển |
| witness; to obey the rules up to $n$ | nhân chứng; tuân theo các quy tắc đến $n$ |
| axiom of dependent choice; axiom of countable choice | tiên đề chọn phụ thuộc; tiên đề chọn đếm được |
| tuple; entry; cell, block (of the algorithm of Section 2.9); twins | bộ; thành phần; ô, khối; phần tử song sinh |
| class function; automorphism; homogeneous forcing | hàm lớp; tự đẳng cấu; forcing thuần nhất |
| the theory ZF without the power set axiom; the axioms of ZF without the power set axiom | lý thuyết ZF không có tiên đề tập lũy thừa; các tiên đề của ZF, trừ tiên đề tập lũy thừa |
| guess; to catch (a set at a place); place; to escape; guessing game | phỏng đoán; bắt được (một tập tại một chỗ); chỗ; thoát; trò chơi phỏng đoán |
| node; root; level; immediate successor; branch; ladder (of a tree) | đỉnh; gốc; tầng; đỉnh kế tiếp trực tiếp; nhánh; thang |
| normal tree; ramified set; rigid tree; to seal an antichain | cây chuẩn tắc; tập phân nhánh; cây cứng; niêm phong một phản xích |
| club filter; closure points (of a function); birthday (of a set in L) | bộ lọc club; điểm đóng; ngày sinh |
| entry (of a name); an entry counts; clause (of a definition) | mục, in small letters, because Mục with a number is a section; mục đó được tính; điều khoản, because Mệnh đề is a proposition |
| to force; $p$ decides $\varphi$; statement about names; forcing table | cưỡng bức; $p$ quyết định $\varphi$; phát biểu về các tên; bảng cưỡng bức |
| domain of a name; level of a name; to glue names | miền xác định của tên; tầng của tên; dán các tên |
| generic over $M$; generic for $\mathbb{P}$ over $M$ | generic trên $M$; generic trên $\mathbb{P}$ đối với $M$ |
| forcing argument; metatheory; base theory; normal form | lập luận forcing; siêu lý thuyết; lý thuyết cơ sở; dạng chuẩn |
| open dense set of conditions; predense set; dense below $p$ | tập điều kiện mở trù mật; tập tiền trù mật; trù mật dưới $p$ |
| incompatible conditions; stronger (condition); equal in strength; atomless | các điều kiện không tương thích; mạnh hơn; mạnh như nhau; không có nguyên tử |
| to meet (a dense set); downward closure; greatest common extension | gặp; bao đóng xuống dưới; mở rộng chung lớn nhất |
| complete embedding; reduction; separative quotient; join; meet | phép nhúng đầy đủ; thu gọn; thương phân tách; cận trên nhỏ nhất; cận dưới lớn nhất |
| piece (of a set to be built); demand; to collapse a cardinal | mẩu; yêu cầu; làm sụp bản số |
| Polish space; clopen set | không gian Ba Lan; tập vừa đóng vừa mở |
| sunflower; petal; root (of a Δ-system) | hoa hướng dương; cánh hoa; lõi |
| support of a name; thin tree; random real | giá của tên; cây mảnh; số thực ngẫu nhiên |
| to dominate (a function); meagre set | trội hơn; tập gầy |
| master condition; predense below $q$ | điều kiện chủ của $X$, with the English in brackets the first time; tiền trù mật dưới $q$ |
| end extension; initial part; to add a club inside a stationary set | mở rộng cuối; phần đầu; thêm một tập club vào trong một tập dừng |
| centered set of conditions; decreasing sequence; lower bound | tập điều kiện có tâm; dãy giảm; cận dưới |
| law of order; law of cofinality; to break a law; rule (of the calculator) | luật thứ tự; luật độ đồng cuối; vi phạm một luật; quy tắc |
| Easton product; coordinate; full support; lower part and upper part at $\lambda$ | tích Easton; tọa độ; giá đầy đủ; phần dưới và phần trên tại $\lambda$ |
| class poset; proper class; definable with parameters | poset lớp; lớp thực sự; định nghĩa được với tham số |
| almost disjoint functions; regressive function; possible cofinalities; gimel function | các hàm hầu rời nhau; hàm lùi; các độ đồng cuối có thể có; hàm gimel |
| bookkeeping; bookkeeping function; turn; task; pairing function | sổ phân lượt; hàm phân lượt; lượt; nhiệm vụ; hàm ghép cặp |
| tower; tower number; pseudo-intersection; pseudo-intersection number | tháp; số tháp; giả giao; số giả giao |
| strong finite intersection property; dominating set; σ-centered | tính chất giao hữu hạn mạnh; tập trội; $\sigma$-có tâm |
| step, support (of an iteration) | bước; giá (của phép lặp) |
| splitting (of a surjective homomorphism); generator; basis element | phép tách; phần tử sinh; phần tử cơ sở |
| supercompact cardinal; measurable cardinal; stationary set | bản số siêu compact; bản số đo được; tập dừng |
| large set, small set (for an ultrafilter); two-valued measure | tập lớn, tập nhỏ; độ đo hai giá trị |
| exacting cardinal; extendible cardinal; Ultimate $L$; dichotomy theorem | bản số khắt khe; bản số mở rộng được; $L$ tối hậu; định lý phân đôi |
| ultrapower axiom; set-like relation; restriction (of an embedding) | tiên đề siêu lũy thừa; quan hệ giống tập; thu hẹp |
| seed (of a computation); instance (of a Lean theorem); preprint | giá trị khởi đầu; thể hiện; bản thảo công bố trước |
| proof assistant; library; repository | trợ lý chứng minh; thư viện; kho mã |
| game; player; move; play (one run of a game); position | trò chơi; người chơi; nước đi; ván; thế |
| determinacy; analytic, Borel, projective determinacy | tính xác định; tính xác định giải tích, Borel, xạ ảnh |
| a game is determined | trò chơi là trò chơi xác định; not "được xác định", which reads as "is defined" |
| open game; auxiliary game; backward induction | trò chơi mở; trò chơi phụ; quy nạp lùi |
| boldface, lightface; coanalytic set; universal set; section | chữ đậm, chữ mảnh; tập đối giải tích; tập phổ dụng; lát cắt |
| regularity property (of a set of reals); envelope; symmetric difference | tính chất chính quy; bao; hiệu đối xứng |
| Kleene-Brouwer order; number (of a coded object); coin measure | thứ tự Kleene-Brouwer; số hiệu; độ đo tung đồng xu |
| Woodin cardinal; dependent choice; countable choice | bản số Woodin; tiên đề chọn phụ thuộc; tiên đề chọn đếm được |
| kernel (of a proof assistant); type checker; calculus (of proofs) | nhân kiểm tra, as in F4; chương trình kiểm tra kiểu; hệ suy dẫn |
| deep embedding; derivation; schema; term (of a language) | phép nhúng sâu; suy dẫn; sơ đồ; hạng thức |
| sets as trees; equal as sets; Boolean-valued model | tập hợp như cây; bằng nhau như các tập hợp; mô hình giá trị Boole |
| abbreviation (in a library); archive; repository | cách viết tắt; kho lưu trữ; kho mã |
| claim of the authors; constructive; sheaf | lời công bố của tác giả; kiến thiết; bó |
| axiom of collection; member (of a Δ-system) | tiên đề thu thập; thành viên |

### 5.37 Diophantine approximation (T8)

These words were decided from the plan (docs/plan/75_t8.md) and compared with the registry, with Sections 5.19 (T2) and 5.23 (T3), and with the pages of T2 and N16. They hold for the whole volume. The words of T1, T2, A5, N3, N5, N6 and N16 stay. When a chapter makes a word a registry concept, the registry term rules.

These words have no firm source and wait for a native reader (#2560): successive minima, polar body, transference principle, gap principle, measure of irrationality, measure of transcendence, very well approximable, interpolation determinant, zero estimate, norm form, winning set, subword complexity, nondegenerate solution and house. The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| Diophantine approximation; Diophantine equation; Diophantine | xấp xỉ Diophantus; phương trình Diophantus; Diophantus, always with this spelling and never Đi-ô-phăng |
| approximation (the act; a fraction near α) | phép xấp xỉ or sự xấp xỉ; phân số xấp xỉ. Phân số hội tụ is the convergent of T1 and is not used for another fraction |
| to approximate; approximable by fractions | xấp xỉ; xấp xỉ được bằng các phân số |
| badly approximable (number, vector); very well approximable; well approximable | xấp xỉ kém, as in N16; xấp xỉ rất tốt; xấp xỉ tốt. As a noun: số xấp xỉ rất tốt |
| best approximation; semiconvergent; partial quotient | xấp xỉ tốt nhất; phân số hội tụ trung gian; thương riêng |
| bound; upper bound, lower bound; to bound | cận; cận trên, cận dưới; chặn. Bound is never giới hạn |
| effective, ineffective (bound, constant, theorem) | hữu hiệu, không hữu hiệu, as in T3. Tính được stays for computability |
| irrationality exponent; irrationality measure; transcendence measure | số mũ vô tỉ; độ đo tính vô tỉ; độ đo tính siêu việt. The last two are functions that bound from below, not measures of N6, and Chapter 3 says so once |
| measure (Lebesgue); measure zero; almost every, almost no | độ đo (Lebesgue); độ đo không; hầu mọi, hầu như không có. Hầu mọi số stands before a noun, and the registry phrase hầu khắp nơi is for almost everywhere |
| transcendental; transcendence; algebraic | siêu việt; tính siêu việt; đại số |
| algebraically independent; linearly independent over $\mathbb{Q}$ | độc lập đại số; độc lập tuyến tính trên $\mathbb{Q}$ |
| lattice; covolume; reduced basis; sublattice | dàn, as in T2; đối thể tích; cơ sở rút gọn; dàn con. Lưới is the plane lattice of G2 and is not used here |
| convex body; symmetric convex body; Minkowski's convex body theorem | vật lồi; vật lồi đối xứng; định lý Minkowski về vật lồi, as in T2. P8 says vật thể lồi, and that word stays there |
| successive minima; first minimum | các cực tiểu liên tiếp; cực tiểu thứ nhất |
| polar body; dual lattice | vật đối cực; dàn đối ngẫu |
| parametric body; compound body | vật lồi có tham số; vật lồi ghép |
| linear form; system of linear forms; norm form | dạng tuyến tính; hệ dạng tuyến tính; dạng norm. Dạng chuẩn is the normal form of A2 and F4, so the norm form keeps the English word; the norm of a number stays chuẩn |
| linear form in logarithms | dạng tuyến tính của các lôgarit |
| height (of a number, of a polynomial, of a point); naive height; Weil height | độ cao; độ cao ngây thơ; độ cao Weil. Chiều cao is the length in a figure. The height of a plane is độ cao của mặt phẳng |
| house (of an algebraic number) | nhà, as in T2, always with the noun: nhà của số đại số α |
| place; finite place; infinite place; local degree | chỗ; chỗ hữu hạn; chỗ vô hạn; bậc địa phương |
| unit; S-unit; S-integer; unit equation | phần tử khả nghịch; phần tử S-khả nghịch; S-số nguyên; phương trình phần tử S-khả nghịch. Đơn vị is the unit of measure and is not used for a unit of a ring |
| root of unity; reciprocal polynomial | căn của đơn vị, the only use of đơn vị here; đa thức thuận nghịch |
| multiplicatively independent, dependent; reversed polynomial | độc lập nhân tính, phụ thuộc nhân tính; đa thức đảo ngược |
| reduction (of Baker and Davenport); first bound (before a reduction) | phép rút gọn; cận ban đầu |
| computable constant; explicit bound | hằng số tính được; cận tường minh. Hữu hiệu is only for effective |
| strip, half width (in the reduction); distance to the nearest integer | dải, nửa bề rộng; khoảng cách đến số nguyên gần nhất |
| imaginary quadratic field with class number one; consecutive powers; exact power (of a prime that divides) | trường bậc hai ảo có số lớp bằng một; hai lũy thừa liên tiếp; lũy thừa đúng |
| auxiliary function; auxiliary polynomial | hàm phụ trợ; đa thức phụ trợ |
| exponential polynomial; exponential sum | đa thức mũ; tổng các hàm mũ, or tổng mũ for the sums of T3 and N10 |
| index (of a polynomial at a point); index (of a sublattice) | chỉ số for both; the text always says chỉ số của $P$ tại điểm or chỉ số của dàn con |
| to vanish at a point; order of vanishing; zero estimate | triệt tiêu tại một điểm; cấp triệt tiêu; ước lượng không điểm |
| zero (of a function); root (of a polynomial); solution (of an equation) | không điểm; nghiệm; nghiệm. When a polynomial and an equation occur in one sentence, write nghiệm của đa thức and nghiệm của phương trình |
| gap principle; gap | nguyên lý khoảng trống; khoảng trống |
| transference principle; mass transference principle | nguyên lý chuyển; nguyên lý chuyển khối lượng |
| pigeonhole principle | nguyên lý chuồng bồ câu, the registry word. Nguyên lý Dirichlet is not used, because of the theorem of Dirichlet |
| subspace; proper subspace; hyperplane | không gian con; không gian con thực sự; siêu phẳng |
| subword; subword complexity; automatic number | từ con; độ phức tạp từ con; số tự động |
| degenerate, nondegenerate solution; vanishing subsum | nghiệm suy biến, nghiệm không suy biến; tổng con bằng không |
| primitive (point, solution); primitive polynomial | nguyên thủy; đa thức nguyên bản |
| integral point; integer point; rational point | điểm nguyên; điểm nguyên or điểm có tọa độ nguyên; điểm hữu tỉ |
| game; winning set; winning strategy; Alice, Bob | trò chơi; tập thắng; chiến lược thắng; Alice, Bob |
| zero-one law; limsup set | luật 0-1, as in P4; tập giới hạn trên |
| ball; mass (of a measure); mass distribution | hình cầu, or khoảng on the line; khối lượng; phân bố khối lượng |
| spectrum (of Lagrange, of Markov) | phổ. It has no link with the spectrum of an operator, and Chapter 2 says so once |
| Roth's theorem | định lý Roth về xấp xỉ at the first use in a chapter, because N16 and D7 have another theorem of Roth |
| Hermite's theorem; Lindemann's theorem; Liouville's theorem | định lý Hermite về $e$; định lý Lindemann về $\pi$; định lý Liouville về xấp xỉ. The theorems of T2 and N5 with the same names keep their full names |
| conjecture; open problem; heuristic argument | giả thuyết; bài toán mở; lập luận kinh nghiệm |
| milestone (of the volume); stated without proof | cột mốc; được phát biểu mà không chứng minh |
| best denominator; common denominator; error (of a denominator) | mẫu số tốt nhất; mẫu số chung; sai số |
| lattice point; integer relation | điểm dàn; hệ thức nguyên |
| minimal vectors; to attain (a minimum); i-th minimum | các vectơ đạt cực tiểu; đạt; cực tiểu liên tiếp thứ $i$ |
| exponent of approximation; target (of Kronecker's theorem); to come near | số mũ xấp xỉ; điểm đích; đến gần, never hội tụ for a set of multiples |
| size-reduced; Lovász condition; swap, exchange (in LLL) | rút gọn độ dài; điều kiện Lovász; bước đổi chỗ |
| stacked bases; flag; octahedron; half axis | các cơ sở xếp chồng; cờ; khối tám mặt; bán trục |
| approximation constant; equivalent numbers; joining matrix | hằng số xấp xỉ; các số tương đương; ma trận nối hai số |
| tail (of a continued fraction); from some place on; after a shift; block | phần đuôi; từ một chỗ nào đó trở đi; sau một phép dịch; khối |
| sail; corner of a sail | cánh buồm; đỉnh |
| neighbor (of a Markov triple); descent; uniqueness conjecture | bộ ba kề (T1 says láng giềng); phép xuống thang; giả thuyết duy nhất |
| Hall's ray; to crowd at 3 | tia Hall; dồn về $3$ |
| Padé approximant; type; exact order of the error | xấp xỉ Padé, with the English in brackets once; kiểu; cấp đúng của sai số |
| three-distance theorem; almost all q; Zaremba's conjecture | định lý ba khoảng cách; hầu hết $q$; giả thuyết Zaremba |
| Hermite's identity, Hermite's integral; Beukers's integral; integrand | đồng nhất thức Hermite, tích phân Hermite; tích phân Beukers; hàm dưới dấu tích phân |
| Hermite fractions, Beukers fractions; form $a - b\xi$ | các phân số Hermite, các phân số Beukers; dạng |
| residual set, meagre set; Hausdorff dimension zero | tập phần dư, tập gầy; số chiều Hausdorff bằng không |
| telescoping sum; base (of a power); critical point | tổng thu gọn; cơ số; điểm tới hạn |
| zero of order $s$ | không điểm cấp $s$ |
| Mahler's classes; $S$-number, $U$-number; squaring the circle | các lớp của Mahler; số $S$, số $U$; cầu phương hình tròn |
| house of $x$, bound for a house; denominator of an algebraic number | nhà của $x$, cận của nhà, and the first use says nhà (house); mẫu số của số đại số $x$ |
| value of $\alpha^\beta$, value of $\log\alpha$; form with logarithms | giá trị của $\alpha^\beta$, giá trị của $\log\alpha$; cách phát biểu với lôgarit |
| unknown; spare unknown; box (of integer vectors); solution of a system | ẩn; ẩn dư; hộp; nghiệm của hệ |
| multiplicity; counted with multiplicity; order (of a zero, of a derivative) | bội của không điểm; tính cả bội; cấp for both |
| maximum principle (of N5); circle of integration; entire function | nguyên lý môđun cực đại; đường tròn lấy tích phân; hàm nguyên |
| Gelfond's auxiliary function; first value that is not zero; gain, cost (of a choice) | hàm phụ trợ của Gelfond; giá trị khác không đầu tiên; cái lợi, cái giá |
| conjecture on four exponentials; preprint; refereed | giả thuyết bốn hàm mũ; bản thảo; đã qua phản biện |
| divided derivative $\partial_{jh}$ | đạo hàm chia, with the English in brackets once: đạo hàm riêng chia cho các giai thừa. D5 says đạo hàm Hasse for the same operation on the polynomials of codes |
| weight (of a variable, of a term); order of the choices | trọng số; thứ tự các lựa chọn |
| minor; Cauchy-Binet formula; Smith normal form; Gauss's lemma | định thức con; công thức Cauchy-Binet; dạng chuẩn Smith; bổ đề Gauss |
| kernel lattice; fundamental domain; cross product | dàn các nghiệm; miền cơ bản; tích có hướng |
| Wronskian; discriminant | định thức Wronski; biệt thức |
| Thue's polynomial; two solutions exclude each other | đa thức của Thue; hai nghiệm loại trừ lẫn nhau |
| minimal polynomial over $\mathbb{Z}$; leading coefficient; fraction in lowest terms | đa thức tối tiểu trên $\mathbb{Z}$; hệ số cao nhất; phân số tối giản |
| asymptote; Newton's method; slice (of a cube) | đường tiệm cận; phương pháp Newton; lát cắt |
| sup norm; geometric mean; sharp form (of a lemma) | chuẩn sup; trung bình nhân; dạng chặt nhất |
| Siegel's exponent, Dyson's exponent; Vojta's height conjecture | số mũ của Siegel, số mũ của Dyson; giả thuyết Vojta về độ cao |
| Roth's lemma; generalized Wronskian; multi-index | bổ đề Roth; định thức Wronski suy rộng; đa chỉ số |
| counting lemma; share (of the points); exponential moment method; Hoeffding's lemma, Hoeffding's inequality | bổ đề đếm; tỉ lệ; phương pháp mômen mũ; bổ đề Hoeffding, bất đẳng thức Hoeffding |
| lexicographic order; total (of an order); in each coordinate | thứ tự từ điển; toàn phần; theo từng tọa độ |
| auxiliary polynomial; integer combination | đa thức phụ trợ; tổ hợp nguyên |
| term (of a polynomial, of a Taylor expansion); term (of a series) | hạng tử; số hạng |
| good fractions; balance of the degrees; bracket (of a formula) | phân số tốt; sự cân bằng của các bậc; biểu thức trong ngoặc |
| derivation (of a field); split (of $P$); loss (of index) | phép lấy đạo hàm; phép tách; phần mất |
| window (of denominators); law of Gauss and Kuzmin | cửa sổ; luật Gauss-Kuzmin |
| several places; product formula; absolute height | nhiều chỗ; công thức tích; độ cao tuyệt đối |
| Ridout's theorem; Lang's theorem; theorem of Davenport and Roth; Schmidt's subspace theorem | định lý Ridout; định lý Lang; định lý Davenport và Roth; định lý không gian con Schmidt |
| Waring's problem; fractional part | bài toán Waring; phần lẻ |
| truncated (of the height conjecture); dictionary (of Vojta) | với hàm đếm cắt cụt; từ điển |
| effective; computable | hữu hiệu; tính được |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | successive minima; Minkowski's second theorem; polar body | các cực tiểu liên tiếp; định lý Minkowski thứ hai; vật đối cực |
| 1 | Khinchin's transference principle; Kronecker's approximation theorem | nguyên lý chuyển của Khinchin; định lý xấp xỉ Kronecker |
| 1 | badly approximable vector; LLL-reduced basis | vectơ xấp xỉ kém; cơ sở rút gọn LLL |
| 2 | Lagrange spectrum; Markov spectrum; Markov number; Markov's theorem on the spectrum | phổ Lagrange; phổ Markov; số Markov; định lý Markov về phổ |
| 2 | continued fraction of $e$; Padé approximant; irrationality exponent | liên phân số của $e$; xấp xỉ Padé; số mũ vô tỉ |
| 2 | three-distance theorem; Zaremba's conjecture | định lý ba khoảng cách; giả thuyết Zaremba |
| 3 | measure of irrationality; measure of transcendence; auxiliary function | độ đo tính vô tỉ; độ đo tính siêu việt; hàm phụ trợ |
| 3 | Hermite's theorem; Lindemann's theorem | định lý Hermite về $e$; định lý Lindemann về $\pi$ |
| 3 | Liouville's constant; Hermite fractions | hằng số Liouville; các phân số Hermite |
| 4 | Lindemann-Weierstrass theorem; exponential sum with algebraic coefficients | định lý Lindemann-Weierstrass; tổng các hàm mũ với hệ số đại số |
| 4 | E-function; Siegel-Shidlovskii theorem; Schanuel's conjecture | hàm E; định lý Siegel-Shidlovskii; giả thuyết Schanuel |
| 4 | formal sum; value of a formal sum; complete formal sum; leading exponent | tổng hình thức; giá trị của tổng hình thức; tổng hình thức đầy đủ; số mũ cao nhất |
| 4 | full set of conjugates; group ring; relation; arc and chord | tập liên hợp đầy đủ; vành nhóm; hệ thức; cung và dây cung |
| 5 | Gelfond-Schneider theorem; Hilbert's seventh problem; Siegel's lemma | định lý Gelfond-Schneider; bài toán thứ bảy của Hilbert; bổ đề Siegel |
| 5 | interpolation determinant; six exponentials theorem; Liouville's inequality | định thức nội suy; định lý sáu hàm mũ; bất đẳng thức Liouville |
| 6 | linear form in logarithms; Baker's theorem; Baker-Wüstholz theorem; Matveev's theorem | dạng tuyến tính của các lôgarit; định lý Baker; định lý Baker-Wüstholz; định lý Matveev |
| 6 | absolute Weil height; logarithmic Weil height; Mahler measure | độ cao Weil tuyệt đối; độ cao Weil lôgarit; độ đo Mahler |
| 6 | Northcott's theorem; Lehmer's problem; Baker-Davenport reduction | định lý Northcott; bài toán Lehmer; phép rút gọn Baker-Davenport |
| 7 | Bombieri-Vaaler theorem; index of a polynomial; auxiliary polynomial | định lý Bombieri-Vaaler; chỉ số của một đa thức; đa thức phụ trợ |
| 7 | Thue's theorem on approximation; gap principle; Dyson's theorem; effective bound | định lý Thue về xấp xỉ; nguyên lý khoảng trống; định lý Dyson; cận hữu hiệu |
| 8 | Roth's theorem on approximation; Roth's lemma; generalized Wronskian; Ridout's theorem | định lý Roth về xấp xỉ; bổ đề Roth; định thức Wronski suy rộng; định lý Ridout |
| 9 | Schmidt's subspace theorem; parametric subspace theorem; $p$-adic subspace theorem | định lý không gian con Schmidt; định lý không gian con dạng tham số; định lý không gian con $p$-adic |
| 9 | norm form equation; theorem of Adamczewski and Bugeaud | phương trình dạng norm; định lý Adamczewski-Bugeaud |
| 9 | primitive normal; dual forms; duality; height of a subspace | pháp vectơ nguyên thủy; các dạng đối ngẫu; tính đối ngẫu; độ cao của một không gian con |
| 9 | multihomogeneous of degree $r$; block; index along hyperplanes; Roth's lemma for hyperplanes | thuần nhất theo từng khối với bậc $r$; khối; chỉ số dọc theo các siêu phẳng; bổ đề Roth cho siêu phẳng |
| 9 | penultimate minimum; dichotomy; Davenport's lemma; broken line | cực tiểu áp chót; hai khả năng; bổ đề Davenport; đường gấp khúc |
| 9 | $p$-th compound of a body; Mahler's theorem on compound bodies; exterior product | vật lồi ghép thứ $p$; định lý Mahler về các vật lồi ghép; tích ngoài |
| 9 | restriction (of a form); proportional forms; binary quadratic form | dạng thu hẹp; các dạng tỉ lệ với nhau; dạng toàn phương hai biến |
| 9 | digits, repeated blocks; word; eventually periodic; gap (between digits) | chữ số, các khối lặp lại; từ; tuần hoàn từ một chỗ nào đó trở đi; khoảng cách |
| 9 | linear recurrence; finitely generated ring; unit equation | dãy truy hồi tuyến tính; vành hữu hạn sinh; phương trình phần tử khả nghịch |
| 10 | Thue equation; Thue-Mahler equation; hypergeometric method; nondegenerate solution | phương trình Thue; phương trình Thue-Mahler; phương pháp siêu bội; nghiệm không suy biến |
| 10 | Mason-Stothers theorem; abc conjecture; Siegel's theorem on integral points | định lý Mason-Stothers; giả thuyết abc; định lý Siegel về điểm nguyên |
| 10 | minimal block; partial sum; zero of a recurrence; gap (between solutions) | khối tối tiểu; tổng riêng; số không của dãy truy hồi; khoảng trống |
| 10 | first bound; reduction; interval arithmetic; regulator; resultant | cận ban đầu; phép rút gọn; số học khoảng; số điều chỉnh; kết thức |
| 10 | smooth model; unramified cover; hyperplane section; Jacobian | mô hình trơn; phủ không phân nhánh; thiết diện siêu phẳng; đa tạp Jacobi |
| 11 | Gallagher's zero-one law; Duffin-Schaeffer theorem, conjecture; Koukoulopoulos-Maynard theorem | luật 0-1 Gallagher; định lý, giả thuyết Duffin-Schaeffer; định lý Koukoulopoulos-Maynard |
| 11 | very well approximable; Jarník-Besicovitch theorem; mass transference principle | xấp xỉ rất tốt; định lý Jarník-Besicovitch; nguyên lý chuyển khối lượng |
| 11 | Schmidt's game; winning set; Khinchin-Groshev theorem; Littlewood's conjecture | trò chơi Schmidt; tập thắng; định lý Khinchin-Groshev; giả thuyết Littlewood |
| 11 | convergent half, divergent half; overlap; independent on average; independent in pairs | nửa hội tụ, nửa phân kỳ; phần chồng nhau; độc lập theo trung bình; độc lập từng đôi |
| 11 | point of density; mass distribution principle; full measure; translate; strip | điểm mật độ; nguyên lý phân bố khối lượng; độ đo toàn phần; tập tịnh tiến; dải |
| 11 | game: move; round; stage; strategy; to run away | nước đi; lượt; giai đoạn; chiến lược; chạy ra xa |
| 11 | weak inhomogeneous conjecture; weighted badly approximable pair | giả thuyết không thuần nhất yếu; cặp xấp xỉ kém với các trọng số |

Volumes named in the front and back matter: T3 Lý thuyết số giải tích; T5 Trường địa phương; T13 Điểm hữu tỉ; T21 Độ cao và giao bất thường; T22 Siêu việt và chu kỳ; N16 Lý thuyết ergodic.

### 5.38 Computational complexity (D14)

These words were decided from the plan (docs/plan/76_d14.md) and compared with the registry and with the Vietnamese pages of F5, D12, D4, D5 and C9. They hold for the whole volume. The words of F2, F5, D1, D3, D4, D5, D12, A2, P1 and P4 stay. When a chapter makes a word a registry concept, the registry term rules.

These words have no firm source and wait for a native reader (#2560): time-constructible, oblivious machine, catalytic register, tally set, paddable set, advice, promise problem, parsimonious, permanent, forrelation, algebrization, gap problem, assignment tester and label cover. The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| time, memory, space (of a machine); logarithmic space | thời gian; bộ nhớ; không gian; không gian lôgarit. Không gian is the word in the names of classes and theorems, and bộ nhớ is the everyday word |
| class (of problems); problem; language | lớp; bài toán; ngôn ngữ, only once. A problem is a set of words, as in D12. The names P, NP, EXP, BPP and so on stay in roman type and are never translated |
| to decide; to accept; to reject; to halt | quyết định; chấp nhận; bác bỏ; dừng |
| complete, hard (for a class) | đầy đủ, khó, with the class in front and a hyphen: NP-đầy đủ, PSPACE-đầy đủ, NP-khó, as in D12 |
| reduction; to reduce A to B | phép quy dẫn; quy dẫn A về B, as in F5 and D12. Phép rút gọn is not used for it |
| collapse (of the hierarchy) | sụp đổ; hệ phân cấp đa thức sụp đổ xuống mức thứ hai |
| hierarchy; level | hệ phân cấp; mức. Định lý phân cấp is the name of the theorems of Chapters 1 and 3 |
| nondeterministic; deterministic; to guess | không tất định; tất định; đoán |
| certificate; witness; verifier; prover | chứng chỉ, as in D12; chứng cứ; bộ kiểm chứng, as in D12; bên chứng minh. In Chapter 10 the pair is bộ kiểm chứng and bên chứng minh |
| interactive proof; round; message; transcript | chứng minh tương tác; vòng; thông điệp; bản ghi cuộc trao đổi |
| completeness; soundness (of a verifier) | tính đầy đủ; tính đúng đắn, as in F2. At the first use the text says which error each word bounds |
| coin; to toss a coin; random bit | đồng xu; tung đồng xu; bit ngẫu nhiên |
| padding; to pad | việc chèn thêm ký hiệu; chèn thêm ký hiệu. Đệm is the pad of a cipher in C9 |
| clock; machine with a clock | đồng hồ; máy có đồng hồ |
| head, tape, work tape; read-only input tape | đầu đọc, băng, băng làm việc; băng đầu vào chỉ đọc, as in F5 |
| oblivious (machine) | có đầu đọc không phụ thuộc đầu vào. The short form in a proof is máy lãng quên, with the English word in brackets once |
| oracle; query, question; relative to an oracle | lời sấm, as in F5; câu hỏi; đối với một lời sấm |
| to relativize; barrier | tương đối hóa; rào cản |
| quantifier block; alternation | khối lượng từ; sự luân phiên |
| gate; input gate; fan-in; circuit; uniform family | cổng; cổng đầu vào; số đầu vào của cổng; mạch; họ mạch đều. Chu trình stays for a cycle or circuit of a graph |
| literal; clause; satisfiable; assignment | literal; mệnh đề tuyển, as in D12; thỏa được; phép gán |
| gadget; junction | khối ghép, as in D12; chỗ nối |
| matching; perfect matching; cycle cover | cặp ghép; cặp ghép hoàn hảo; phủ chu trình |
| permanent; determinant | vĩnh thức; định thức |
| vertex, edge, loop, parallel edges; walk; random walk | đỉnh, cạnh, khuyên, cạnh song song; hành trình; bước ngẫu nhiên |
| expander; expansion; second eigenvalue; spectral gap | đồ thị giãn nở; độ giãn nở; trị riêng thứ hai; khe phổ |
| gap (Borodin; gap problem; integrality gap) | khoảng trống for the theorem of Borodin; khoảng cách for a gap problem; khe nguyên for the integrality gap, as in C7. The gap of eigenvalues is khe phổ |
| constraint; alphabet; to satisfy | ràng buộc; bảng chữ cái; thỏa mãn |
| approximation; ratio; scheme; hardness of approximation | phép xấp xỉ; tỉ số; sơ đồ; tính khó xấp xỉ |
| relaxation; rounding | bài toán nới lỏng; phép làm tròn |
| amplitude; superposition; interference | biên độ; sự chồng chất; sự giao thoa. Biên độ has no link with the amplitude of a wave in C6, and Chapter 8 says so once |
| unitary; tensor product | unita; tích tensor, as in A2 |
| hybrid argument | lập luận lai |
| tradeoff; lower bound; to bound | đánh đổi; cận dưới; chặn. Bound is never giới hạn |
| circuit of constant depth; polynomial size | mạch có độ sâu hằng số; cỡ đa thức |
| stated without proof; conjecture; open; claimed, not refereed | được phát biểu mà không chứng minh; giả thuyết; mở; được công bố, chưa qua phản biện |
| milestone (of the volume); oracle world | cột mốc; thế giới có lời sấm |
| the clock runs out; description (of a machine) | đồng hồ hết giờ; mô tả |
| track (of a tape); round; stage; schedule | rãnh; vòng; giai đoạn; thời gian biểu |
| zone; block; full, empty, free; excess; carry | vùng; khối; đầy, rỗng, còn trống; độ dư; phép nhớ |
| path (of a nondeterministic run); tree of runs; choice word | nhánh; cây các lần chạy; từ lựa chọn |
| crossing sequence; border (between two cells) | dãy vượt qua; ranh giới |
| snapshot (of a machine); guess step; carry (the digit) | ảnh tức thời; bước đoán; số nhớ |
| padding function; decoder; marker; chain (of words) | hàm chèn; hàm giải mã; dấu mốc; xích |
| label (of an assignment); leftmost; pruning | nhãn; ngoài cùng bên trái; phép tỉa |
| search problem; solver; solution (of a search problem) | bài toán tìm kiếm; bộ giải; nghiệm. Lời giải is the solution of an exercise |
| visited vertex; token; layer | đỉnh đã tới; quân cờ; tầng |
| branch (of a machine); path (in a graph); winning strategy | nhánh; đường đi; chiến lược thắng |
| list of crossings; table of moves (of the heads); interval (of time) | danh sách các lần vượt qua; bảng của các độ dời; khoảng |
| palindrome; trial division; proper inclusion | xâu đối xứng; phép chia thử; bao hàm thực sự |
| level (of the hierarchy); oracle machine; question tape | mức; máy có lời sấm; băng câu hỏi |
| guessed answers; questions in parallel | các câu trả lời được đoán; các câu hỏi song song |
| existential state, universal state; next vertex (in a game) | trạng thái tồn tại, trạng thái với mọi; đỉnh kế tiếp |
| tidy function; choice word (of an alternating machine) | hàm gọn; từ lựa chọn |
| coin word; fair coin; tie (of a majority vote) | từ gồm các kết quả tung; đồng xu cân đối; hòa phiếu |
| one-sided error; to miss an error | sai số một phía; bỏ sót lỗi |
| edge expansion; asymptotic lower bound; explicit family | độ giãn nở cạnh; cận dưới tiệm cận; họ tường minh |
| snapshot (of a circuit simulation); band, pattern, selection (in Lupanov's circuit) | ảnh tức thời; dải, mẫu, phép chọn |
| leaf, term (of a formula); gain (of a rotation) | lá, hạng tử; độ lợi |
| tally set; commutator; disjoint transpositions | tập đơn ký hiệu; hoán tử, as in A3; các phép đổi chỗ rời nhau |
| term (of a DNF); disjunctive normal form; hit (of a sample) | số hạng; dạng chuẩn tuyển; lần trúng |
| cycle cover; variable graph, clause graph; true cycle, false cycle | phủ chu trình; đồ thị của biến, đồ thị của mệnh đề tuyển; chu trình đúng, chu trình sai |
| random equation; approximate counting, exact counting | phương trình ngẫu nhiên; đếm gần đúng, đếm chính xác |
| path (of a coin or a circuit, Chapter 8); end (of a path); to cancel | đường đi; điểm cuối; triệt tiêu. Nhánh stays for a run of a nondeterministic machine |
| quantum coin; product state; entangled | đồng xu lượng tử; trạng thái tích; vướng víu |
| Hadamard gate; Toffoli gate; controlled NOT; Pauli gates | cổng Hadamard; cổng Toffoli; cổng NOT có điều khiển; các cổng Pauli |
| controlled sign; sign question | cổng đổi dấu có điều khiển; câu hỏi đổi dấu |
| work qubit; output qubit; target (of a gate) | qubit làm việc; qubit đầu ra; đích |
| garbage; to compute backwards; to clear (work qubits); reversible computation | rác; tính ngược lại; xóa; tính toán khả nghịch |
| reflection at the mean; marked place; mark | phép phản xạ qua giá trị trung bình; vị trí được đánh dấu; dấu |
| hybrid (state of the proof of Bennett and others) | trạng thái lai |
| hidden word; promise (in Simon's problem); birthday problem | từ ẩn; lời hứa; bài toán ngày sinh |
| holds with every oracle; advantage; quasi-polynomial size | đúng với mọi lời sấm; lợi thế; cỡ tựa đa thức |
| orthogonal matrix; unit matrix; scalar product; pure tensor; Kronecker product | ma trận trực giao; ma trận đơn vị; tích vô hướng; tensor thuần; tích Kronecker, as in A2 |
| truth table; closed box (an oracle seen only through its answers) | bảng chân trị, as in the registry; hộp kín |
| constructive, large, useful against (of a property in a natural proof); counting property | kiến thiết, lớn, hữu ích đối với; tính chất đếm |
| key (of a function family); test (that tells two families apart); pseudorandom generator | khóa; phép thử; bộ sinh giả ngẫu nhiên, as in Chapter 5 |
| partial function; randomized reduction | hàm bộ phận, as in F5; phép quy dẫn ngẫu nhiên hóa |
| subcube; multilinear extension; to algebrize | khối lập phương con, as in D5; mở rộng đa tuyến tính; đại số hóa được |
| ways around (a barrier) | những con đường vòng |
| generator; seed; adversary; distinguisher (Section 9.9, the GGM tree) | bộ sinh; hạt giống; kẻ tấn công; bộ phân biệt, as in C9 |
| parity (the function); accepting path (of a machine with at most one); coset | hàm chẵn lẻ; nhánh chấp nhận, as in Chapter 4; lớp kề |
| conversation; honest prover; prover that cheats | cuộc trao đổi; bên chứng minh trung thực; bên chứng minh gian dối |
| popular letter; idle step; polylogarithmic | chữ cái phổ biến; bước nghỉ; đa lôgarit |
| local test; local decoding; spoiled variable | phép kiểm tra cục bộ; giải mã cục bộ; biến hỏng |
| tour (travelling salesman); closed walk; terminal | lộ trình; hành trình khép kín; đỉnh đầu cuối |
| semidefinite program; 2-to-2 game | bài toán quy hoạch nửa xác định; trò chơi hai đối hai |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | class DTIME; linear speedup theorem; time-constructible function | lớp DTIME; định lý tăng tốc tuyến tính; hàm dựng được theo thời gian |
| 1 | oblivious Turing machine; time hierarchy theorem; gap theorem of Borodin | máy Turing có đầu đọc không phụ thuộc đầu vào; định lý phân cấp thời gian; định lý khoảng trống của Borodin |
| 1 | class EXP; class NTIME; padding argument | lớp EXP; lớp NTIME; phương pháp chèn thêm ký hiệu |
| 2 | tally set; sparse set; paddable set | tập đơn ký hiệu; tập thưa; tập chèn được |
| 2 | Ladner's theorem; NP-intermediate set; Mahaney's theorem | định lý Ladner; tập NP-trung gian; định lý Mahaney |
| 2 | isomorphic in polynomial time; isomorphism conjecture of Berman and Hartmanis | đẳng cấu trong thời gian đa thức; giả thuyết đẳng cấu của Berman và Hartmanis |
| 2 | left set of a problem; universal search; class TFNP | tập trái của một bài toán; tìm kiếm phổ dụng; lớp TFNP |
| 3 | space class; graph of configurations; space-constructible function | lớp không gian; đồ thị cấu hình; hàm dựng được theo không gian |
| 3 | class L; class NL; class PSPACE; log-space reduction | lớp L; lớp NL; lớp PSPACE; phép quy dẫn không gian lôgarit |
| 3 | path problem in a directed graph; Savitch's theorem; Immerman-Szelepcsényi theorem; inductive counting | bài toán đường đi trong đồ thị có hướng; định lý Savitch; định lý Immerman-Szelepcsényi; phép đếm quy nạp |
| 3 | quantified Boolean formula; generalized geography | công thức Boole có lượng từ; trò chơi địa danh tổng quát |
| 3 | tree evaluation problem; catalytic register | bài toán tính giá trị cây; thanh ghi xúc tác |
| 4 | polynomial hierarchy; satisfiability with k blocks of quantifiers | hệ phân cấp đa thức; bài toán thỏa được với k khối lượng từ |
| 4 | class with an oracle; polynomial-time Turing reduction; class DP | lớp có lời sấm; phép quy dẫn Turing trong thời gian đa thức; lớp DP |
| 4 | alternating Turing machine; time-space tradeoff for satisfiability | máy Turing luân phiên; đánh đổi thời gian và không gian cho bài toán thỏa được |
| 5 | probabilistic Turing machine; class BPP; class RP; class ZPP; class PP | máy Turing xác suất; lớp BPP; lớp RP; lớp ZPP; lớp PP |
| 5 | error reduction; promise problem; polynomial identity testing | giảm sai số; bài toán có hứa hẹn; kiểm tra đồng nhất thức đa thức |
| 5 | undirected path problem; expander graph; expander mixing lemma | bài toán đường đi trong đồ thị vô hướng; đồ thị giãn nở; bổ đề trộn của đồ thị giãn nở |
| 5 | spectral expansion; Gabber-Galil graph | độ giãn nở phổ; đồ thị Gabber-Galil |
| 5 | derandomization | khử ngẫu nhiên |
| 6 | Boolean circuit; size of a circuit; depth of a circuit | mạch Boole; cỡ của mạch; độ sâu của mạch |
| 6 | advice; class P/poly; circuit value problem; P-complete | lời khuyên; lớp P/poly; bài toán giá trị của mạch; P-đầy đủ |
| 6 | Adleman's theorem; Karp-Lipton theorem; Barrington's theorem | định lý Adleman; định lý Karp-Lipton; định lý Barrington |
| 6 | class NC; class AC⁰; branching program | lớp NC; lớp AC⁰; chương trình rẽ nhánh |
| 6 | Nisan-Wigderson generator | bộ sinh Nisan-Wigderson |
| 7 | class #P; parsimonious reduction; #P-complete | lớp #P; phép quy dẫn bảo toàn số nghiệm; #P-đầy đủ |
| 7 | permanent of a matrix; Valiant's theorem on the permanent | vĩnh thức của ma trận; định lý Valiant về vĩnh thức |
| 7 | Valiant-Vazirani theorem; class ⊕P; Toda's theorem | định lý Valiant-Vazirani; lớp ⊕P; định lý Toda |
| 7 | fully polynomial randomized approximation scheme; downward self-reducible | sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ; tự quy dẫn xuống dưới |
| 8 | qubit; quantum state; quantum measurement; entangled state | qubit; trạng thái lượng tử; phép đo lượng tử; trạng thái vướng víu |
| 8 | no-cloning theorem; quantum gate; quantum circuit; class BQP | định lý không sao chép; cổng lượng tử; mạch lượng tử; lớp BQP |
| 8 | Simon's problem; quantum query; hybrid lower bound for quantum search; forrelation | bài toán Simon; câu hỏi lượng tử; cận dưới lai cho tìm kiếm lượng tử; tương quan Fourier (forrelation) |
| 9 | proof that relativizes; relativization barrier; random oracle | chứng minh tương đối hóa được; rào cản tương đối hóa; lời sấm ngẫu nhiên |
| 9 | natural proof; pseudorandom function family against circuits; minimum circuit size problem | chứng minh tự nhiên; họ hàm giả ngẫu nhiên đối với các mạch; bài toán kích thước mạch nhỏ nhất |
| 9 | algebrization; low-degree extension | đại số hóa lời sấm; mở rộng bậc thấp |
| 10 | interactive protocol; class IP; graph non-isomorphism problem | giao thức tương tác; lớp IP; bài toán đồ thị không đẳng cấu |
| 10 | class AM; class MA; protocol with public coins; set lower bound protocol | lớp AM; lớp MA; giao thức với đồng xu công khai; giao thức cận dưới cho lực lượng của tập |
| 10 | sum-check protocol; arithmetization; linearization operator | giao thức kiểm tra tổng; số học hóa; toán tử tuyến tính hóa |
| 10 | Shamir's theorem; multi-prover interactive proof | định lý Shamir về IP; chứng minh tương tác với nhiều bên chứng minh |
| 11 | PCP verifier; PCP theorem; gap problem | bộ kiểm chứng PCP; định lý PCP; bài toán có khoảng cách |
| 11 | constraint satisfaction problem; constraint graph; unsat value | bài toán thỏa mãn ràng buộc; đồ thị ràng buộc; giá trị không thỏa |
| 11 | gap amplification; powering of a constraint graph | khuếch đại khoảng cách; phép lũy thừa đồ thị ràng buộc |
| 11 | linearity test; Blum-Luby-Rubinfeld theorem | phép thử tính tuyến tính; định lý Blum-Luby-Rubinfeld |
| 11 | assignment tester; alphabet reduction | bộ thử phép gán; phép thu nhỏ bảng chữ cái |
| 12 | NP optimization problem; approximation algorithm; approximation ratio | bài toán tối ưu NP; thuật toán xấp xỉ; tỉ số xấp xỉ |
| 12 | polynomial-time approximation scheme; MAX-3SAT; APX-hard | sơ đồ xấp xỉ thời gian đa thức; MAX-3SAT; APX-khó |
| 12 | gap-preserving reduction; label cover problem; parallel repetition theorem | phép quy dẫn giữ khoảng cách; bài toán phủ nhãn; định lý lặp song song |
| 12 | Håstad's three-bit theorem; Goemans-Williamson algorithm; integrality gap; unique games conjecture | định lý ba bit của Håstad; thuật toán Goemans-Williamson; khe nguyên; giả thuyết trò chơi duy nhất |

Volumes named in the front and back matter: A22 Bài toán thỏa mãn ràng buộc; A28 Hạng tensor; C7 Tối ưu tổ hợp; C9 Mật mã học; C38 Tính toán lượng tử; D9 Hàm Boole; D15 Thuật toán ngẫu nhiên hóa; D16 Giả ngẫu nhiên; D24 Độ phức tạp mạch và chứng minh; D25 Chứng minh kiểm tra được theo xác suất; D26 Độ phức tạp chi tiết.

### 5.39 Stochastic calculus (P6)

These words were decided from the plan (docs/plan/77_p6.md) and compared with the registry, with Sections 5.5 (P3), 5.9 (N7), 5.17 (N9), 5.22 (N11) and 5.32 (P8), and with the P4 parts of the audit and the pages of P4 and N9. They hold for the whole volume. The words of P3, P4, N6, N7, N9 and N11 stay: martingale, bộ lọc, thích nghi, khả đoán, thời điểm dừng, chuyển động Brown, biến phân bậc hai, tính Markov mạnh, các điều kiện thông thường, công thức Dynkin, độ trôi, nửa nhóm, toán tử sinh, nghiệm nhớt and phương trình truyền nhiệt. Strict is ngặt, as in P4 Chapters 9 and 11. When a chapter makes a word a registry concept, the registry term rules.

These words have no firm source and wait for a native reader (#2560): progressive, localizing sequence, strict local martingale, covariation, occupation times formula, market price of risk, self-financing, Greeks, verification theorem and stochastic flow. The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| stochastic calculus; stochastic integral; stochastic differential | giải tích ngẫu nhiên; tích phân ngẫu nhiên; vi phân ngẫu nhiên |
| semimartingale; continuous semimartingale | semimartingale, kept like martingale and never nửa martingale; semimartingale liên tục |
| local martingale; strict local martingale; localizing sequence | martingale địa phương; martingale địa phương ngặt; dãy địa phương hóa |
| process of finite variation; quadratic variation process | quá trình có biến phân hữu hạn; quá trình biến phân bậc hai |
| covariation (of two martingales) | biến phân bậc hai chéo. Hiệp biến is covariant in G4 and is not used here |
| bracket (of a martingale); mesh (of a partition) | móc, as in móc Poisson; the title and the definition say quá trình biến phân bậc hai; đường kính (của phân hoạch), as in the registry |
| compensated Poisson process; compensator | quá trình Poisson bù; quá trình bù |
| progressive (process); elementary process | (quá trình) đo được lũy tiến; quá trình sơ cấp |
| Itô integral; Itô isometry; Itô's formula; Itô product rule | tích phân Itô; phép đẳng cự Itô; công thức Itô, as in the P4 table of this audit; quy tắc tích Itô. The name keeps its circumflex: Itô |
| Stratonovich integral; Wiener integral | tích phân Stratonovich; tích phân Wiener |
| left sum, right sum, midpoint sum, trapezoid sum; left endpoint | tổng trái, tổng phải, tổng trung điểm, tổng hình thang; đầu trái |
| stopped process; locally bounded; bounded (process) | quá trình được dừng; bị chặn địa phương; bị chặn |
| associativity (of the integral); martingale transform | tính kết hợp; phép biến đổi martingale, as in P4 |
| Haar basis, Haar system; dyadic partition; polygon (through a path) | cơ sở Haar, hệ Haar; phân hoạch nhị phân; đường gấp khúc, never đa giác |
| Wong-Zakai theorem; correction term; chain rule | định lý Wong-Zakai; số hạng hiệu chỉnh; quy tắc dây chuyền |
| running mean; standard error; exact sampler | trung bình chạy; sai số chuẩn; bộ lấy mẫu chính xác |
| backward heat equation; space-time polynomial | phương trình truyền nhiệt ngược; đa thức không-thời gian |
| polar (point or set); transience; recurrence | tập cực; tính tạm thời; tính hồi quy |
| annulus; walk on spheres | hình vành khăn; bước đi trên các mặt cầu |
| completing the square; cutoff (function); modulus of continuity | đưa về bình phương đủ; hàm cắt; môđun liên tục |
| probabilists' Hermite polynomial; point mass; heavy tail; median | đa thức Hermite của xác suất; khối lượng điểm; đuôi nặng; trung vị |
| hit (a point or a level); reach | chạm; đạt tới |
| stochastic exponential; exponential martingale | hàm mũ ngẫu nhiên; martingale mũ, as in P4 Chapter 12 |
| Bessel process; squared Bessel process | quá trình Bessel; quá trình Bessel bình phương |
| time change; Lévy's characterization | phép đổi thời gian, as in P4 Chapter 5; đặc trưng Lévy của chuyển động Brown |
| stochastic differential equation (SDE) | phương trình vi phân ngẫu nhiên, written in full each time, with no Vietnamese abbreviation |
| strong solution; weak solution | nghiệm mạnh; nghiệm yếu. These are the words of N11 for elliptic equations; the equation in the sentence tells them apart |
| pathwise uniqueness; uniqueness in law | tính duy nhất theo quỹ đạo; tính duy nhất theo phân phối |
| drift; diffusion coefficient; diffusion matrix | độ trôi; hệ số khuếch tán; ma trận khuếch tán |
| geometric Brownian motion; Euler-Maruyama scheme; stochastic flow | chuyển động Brown hình học; lược đồ Euler-Maruyama; luồng ngẫu nhiên |
| start, starting point (of a solution) | điểm xuất phát, with nghiệm xuất phát từ x |
| Picard iteration; Picard iterate; Grönwall's lemma | phép lặp Picard; phần tử lặp Picard; bổ đề Grönwall |
| locally Lipschitz; linear growth condition | Lipschitz địa phương; điều kiện tăng trưởng tuyến tính |
| explosion; explosion time; Lyapunov function; Khasminskii's test | sự bùng nổ, bùng nổ; thời điểm bùng nổ; hàm Lyapunov; tiêu chuẩn Khasminskii |
| Milstein scheme; strong order, weak order; local error, global error | lược đồ Milstein; bậc mạnh, bậc yếu; sai số địa phương, sai số toàn cục |
| root mean square; uncorrelated | căn trung bình bình phương; không tương quan |
| Cox-Ingersoll-Ross equation | phương trình Cox-Ingersoll-Ross |
| martingale problem | bài toán martingale |
| change of measure; density process; Novikov's criterion | phép đổi độ đo; quá trình mật độ; tiêu chuẩn Novikov |
| Cameron-Martin space; inverse Gaussian distribution | không gian Cameron-Martin; phân phối Gauss nghịch đảo |
| Brownian filtration; martingale representation theorem; Itô representation theorem | bộ lọc Brown; định lý biểu diễn martingale; định lý biểu diễn Itô |
| multiple Wiener-Itô integral; Wiener chaos expansion | tích phân Wiener-Itô bội; khai triển hỗn loạn Wiener. Hỗn loạn is also the chaos of dynamical systems in Section 5.1, and the word Wiener stays next to it |
| Malliavin derivative; Clark-Ocone formula | đạo hàm Malliavin; công thức Clark-Ocone |
| local time; occupation times formula | thời gian địa phương; công thức thời gian lưu trú |
| reflected Brownian motion; Skorokhod's reflection lemma | chuyển động Brown phản xạ; bổ đề phản xạ Skorokhod |
| controlled diffusion; control; admissible control | quá trình khuếch tán có điều khiển; điều khiển; điều khiển chấp nhận được |
| value function; dynamic programming principle; verification theorem | hàm giá trị. Hàm giá trị tối ưu is the optimal value function of C4 and is not used here; nguyên lý quy hoạch động, as quy hoạch động in D; định lý kiểm chứng |
| linear quadratic regulator; optimal stopping | bộ điều chỉnh tuyến tính bậc hai, as in Section 5.1 (N4); dừng tối ưu |
| option; European call, European put | quyền chọn; quyền chọn mua kiểu châu Âu, quyền chọn bán kiểu châu Âu |
| strike; maturity; payoff | giá thực hiện; ngày đáo hạn; khoản chi trả |
| claim (contingent claim, in finance; Chapter 8, and Chapter 11 uses it) | quyền lợi tài chính |
| portfolio; self-financing strategy; hedge | danh mục đầu tư; chiến lược tự tài trợ; phòng hộ |
| arbitrage, arbitrage opportunity | kinh doanh chênh lệch giá, cơ hội kinh doanh chênh lệch giá |
| complete market; equivalent martingale measure; market price of risk | thị trường đầy đủ; độ đo martingale tương đương; giá thị trường của rủi ro |
| volatility; implied volatility; local volatility | độ biến động; độ biến động ngụ ý; độ biến động địa phương |
| Greeks (delta, gamma, vega, theta) | các hệ số Hy Lạp (delta, gamma, vega, theta), with the Greek names kept |
| interest rate; stock; bond | lãi suất; cổ phiếu; trái phiếu |
| replicate; replicating portfolio, replicating strategy; pays | sao chép; danh mục sao chép, chiến lược sao chép; chi trả |
| put-call parity; parity (in Chapter 11) | hệ thức ngang giá mua-bán; hệ thức ngang giá, never tính chẵn lẻ |
| digital call; American option; at the money; time to maturity | quyền chọn mua nhị phân; quyền chọn kiểu Mỹ; có giá thực hiện bằng giá cổ phiếu; thời gian còn lại đến ngày đáo hạn |
| forward contract; short position; fair price; quote | hợp đồng kỳ hạn; vị thế bán; giá hợp lý; yết giá |
| admissible strategy; gain, profit; trader | chiến lược chấp nhận được; khoản lãi; nhà giao dịch |
| risk-neutral measure; state prices | độ đo trung hòa rủi ro; giá trạng thái |
| delta hedge; to rebalance; hedging error | phòng hộ delta; tái cân bằng; sai số phòng hộ |
| smile, skew (of the implied volatility); realized volatility; rough volatility | nụ cười, độ lệch (của độ biến động); độ biến động thực hiện; độ biến động gồ ghề |
| forward equation (Dupire) | phương trình tiến |
| free lunch with vanishing risk; fundamental theorem of asset pricing | bữa trưa miễn phí với rủi ro tiến tới không; định lý cơ bản của định giá tài sản |
| control variate; theorem of alternatives; positive orthant | biến kiểm soát; định lý luân phiên; góc tọa độ không âm |
| Itô diffusion; generator of a diffusion | khuếch tán Itô; toán tử sinh của một quá trình khuếch tán |
| Feller semigroup; transition density | nửa nhóm Feller; mật độ chuyển tiếp |
| exit time; mean exit time | thời điểm thoát; thời gian thoát trung bình, as in P4 Chapter 12 |
| invariant law | phân phối bất biến, which is độ đo bất biến of P4 Chapter 2 when it has mass one |
| Langevin diffusion; time reversal of a diffusion | khuếch tán Langevin; phép đảo thời gian của một quá trình khuếch tán, as đảo thời gian của xích in P4 Chapter 6 |
| score in x; score-based diffusion model | hàm điểm theo x, with the word hàm điểm of `score-function` in P2; the P6 score is ∇_x log p_t, the gradient in the state, not the P2 score in the parameter, and the text never links it to that concept; mô hình khuếch tán dựa trên hàm điểm |
| killing (of a path), killed; rate of death; survive; potential; weight | cơ chế giết, bị giết; tốc độ chết; sống sót; thế; trọng số |
| arcsine law; Kac's transform; polynomial growth | luật arcsin; phép biến đổi của Kac; độ tăng đa thức |
| forward equation (Kolmogorov, Fokker-Planck); adjoint; dual | phương trình tiến; toán tử liên hợp; đối ngẫu |
| positive maximum principle; strong continuity; Hille-Yosida theorem | nguyên lý cực đại dương; tính liên tục mạnh; định lý Hille-Yosida |
| Gibbs law; double well; barrier; sampler | phân phối Gibbs; giếng thế đôi; rào thế; bộ lấy mẫu |
| regular (boundary) point; Lebesgue's thorn; punctured disk | điểm chính quy; gai Lebesgue; hình tròn bỏ tâm |
| implicit scheme; tridiagonal system; trapezoid rule; Simpson's rule | lược đồ ẩn; hệ ba đường chéo; công thức hình thang; công thức Simpson |
| Trotter product formula; contraction semigroup; form sum; action (mechanics) | công thức tích Trotter; nửa nhóm co; tổng dạng; tác dụng |
| generative model; neural network; particle; histogram | mô hình sinh; mạng nơ-ron; hạt; biểu đồ tần suất |
| scaling (of Brownian motion) | tính co giãn; phép co giãn for the map, as in P4 Chapter 12 |
| well posed, well-posedness (of a martingale problem) | đặt chỉnh, tính đặt chỉnh, as in N9 |
| tight family, tightness; uniformly elliptic, ellipticity | họ chặt, tính chặt, as in P3; eliptic đều, tính eliptic, as in N11 |
| path space; coordinate process; Wiener measure | không gian quỹ đạo; quá trình tọa độ; độ đo Wiener, as in P3 |
| regular conditional law; kernel; transition function | phân phối có điều kiện chính quy; hạch; hàm chuyển |
| gluing (of two solutions, or of a law and a kernel) | dán lại |
| backward equation; heat kernel; test function; cut-off | phương trình lùi; hạch nhiệt; hàm thử; hàm cắt |
| cylinder set; diagonal argument; limit point; point mass | tập trụ; lập luận đường chéo; điểm giới hạn; khối lượng điểm |
| filtered space; continuation (of a path after a stopping time) | không gian có bộ lọc; phần nối tiếp |
| reflection, mirror image (of a path); long-run average | phép phản xạ, ảnh phản xạ, ảnh gương; trung bình dài hạn |
| no solution is adapted to the completed filtration of B | không nghiệm nào thích nghi với bộ lọc đầy đủ hóa của B. Tanaka's equation is never said to have "no strong solution", in either language |
| controller; running cost; final cost; of finite cost | người điều khiển; chi phí tức thời; chi phí cuối; có chi phí hữu hạn |
| Markov control; feedback; state; horizon | điều khiển Markov; phản hồi; trạng thái; thời hạn, with thời hạn vô hạn for an infinite horizon |
| utility, utility function; relative risk aversion; consumption; short sale | độ thỏa dụng, hàm thỏa dụng; hệ số ngại rủi ro tương đối; tiêu dùng; bán khống |
| perpetual American put; exercise level; reward; discount rate | quyền chọn bán kiểu Mỹ vĩnh viễn; mức thực hiện; phần thưởng; suất chiết khấu |
| smooth fit; continuation region; stopping region; variational inequality; free boundary problem | khớp trơn; miền tiếp tục; miền dừng; bất đẳng thức biến phân; bài toán biên tự do |
| piecewise C² with the corners c_i | thuộc C² từng khúc với các điểm gãy c_i |
| viscosity subsolution, viscosity supersolution; comparison principle; degenerate elliptic; vanishing viscosity | nghiệm dưới nhớt, nghiệm trên nhớt; nguyên lý so sánh; eliptic suy biến; độ nhớt triệt tiêu |
| mean field game; master equation; Nash equilibrium; monotonicity condition | trò chơi trường trung bình; phương trình chủ; cân bằng Nash; điều kiện đơn điệu |
| measurable selection; Cole-Hopf transform; Pontryagin's maximum principle | phép chọn đo được; phép biến đổi Cole-Hopf; nguyên lý cực đại Pontryagin |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | process of finite variation; progressive process; local martingale; localizing sequence; strict local martingale | quá trình có biến phân hữu hạn; quá trình đo được lũy tiến; martingale địa phương; dãy địa phương hóa; martingale địa phương ngặt |
| 1 | quadratic variation process; quadratic covariation; Kunita-Watanabe inequality | quá trình biến phân bậc hai; biến phân bậc hai chéo; bất đẳng thức Kunita-Watanabe |
| 1 | space of martingales bounded in L²; continuous semimartingale | không gian các martingale bị chặn trong L²; semimartingale liên tục |
| 2 | elementary process; Itô integral; Itô isometry | quá trình sơ cấp; tích phân Itô; phép đẳng cự Itô |
| 2 | Wiener integral; Stratonovich integral; Wong-Zakai theorem | tích phân Wiener; tích phân Stratonovich; định lý Wong-Zakai |
| 3 | Itô product rule; Itô's formula; stochastic exponential | quy tắc tích Itô; công thức Itô; hàm mũ ngẫu nhiên |
| 3 | Bessel process; squared Bessel process | quá trình Bessel; quá trình Bessel bình phương |
| 4 | Lévy's characterization of Brownian motion; Dambis-Dubins-Schwarz theorem | đặc trưng Lévy của chuyển động Brown; định lý Dambis-Dubins-Schwarz |
| 4 | complex Brownian motion; conformal invariance of Brownian motion; Burkholder-Davis-Gundy inequality | chuyển động Brown phức; tính bất biến bảo giác của chuyển động Brown; bất đẳng thức Burkholder-Davis-Gundy |
| 5 | stochastic differential equation; strong solution; pathwise uniqueness | phương trình vi phân ngẫu nhiên; nghiệm mạnh; tính duy nhất theo quỹ đạo |
| 5 | geometric Brownian motion; stochastic flow; Euler-Maruyama scheme | chuyển động Brown hình học; luồng ngẫu nhiên; lược đồ Euler-Maruyama |
| 6 | weak solution; uniqueness in law; Yamada-Watanabe theorem | nghiệm yếu; tính duy nhất theo phân phối; định lý Yamada-Watanabe |
| 6 | martingale problem; Stroock-Varadhan theorem | bài toán martingale; định lý Stroock-Varadhan |
| 7 | density process; Girsanov's theorem; Novikov's criterion; Kazamaki's criterion | quá trình mật độ; định lý Girsanov; tiêu chuẩn Novikov; tiêu chuẩn Kazamaki |
| 7 | Cameron-Martin space; Cameron-Martin theorem; inverse Gaussian distribution | không gian Cameron-Martin; định lý Cameron-Martin; phân phối Gauss nghịch đảo |
| 8 | Itô representation theorem; martingale representation theorem; Brownian filtration | định lý biểu diễn Itô; định lý biểu diễn martingale; bộ lọc Brown |
| 8 | multiple Wiener-Itô integral; Wiener chaos expansion; Malliavin derivative; Clark-Ocone formula | tích phân Wiener-Itô bội; khai triển hỗn loạn Wiener; đạo hàm Malliavin; công thức Clark-Ocone |
| 9 | local time; Tanaka's formula; Itô-Tanaka formula; occupation times formula | thời gian địa phương; công thức Tanaka; công thức Itô-Tanaka; công thức thời gian lưu trú |
| 9 | Skorokhod's reflection lemma; reflected Brownian motion; Ray-Knight theorem | bổ đề phản xạ Skorokhod; chuyển động Brown phản xạ; định lý Ray-Knight |
| 10 | controlled diffusion; value function; dynamic programming principle | quá trình khuếch tán có điều khiển; hàm giá trị; nguyên lý quy hoạch động |
| 10 | Hamilton-Jacobi-Bellman equation; verification theorem; linear quadratic regulator | phương trình Hamilton-Jacobi-Bellman; định lý kiểm chứng; bộ điều chỉnh tuyến tính bậc hai |
| 10 | Merton problem; optimal stopping; viscosity solution | bài toán Merton; dừng tối ưu; nghiệm nhớt |
| 11 | self-financing strategy; arbitrage opportunity; equivalent martingale measure; complete market | chiến lược tự tài trợ; cơ hội kinh doanh chênh lệch giá; độ đo martingale tương đương; thị trường đầy đủ |
| 11 | European option; Black-Scholes equation; Black-Scholes formula | quyền chọn kiểu châu Âu; phương trình Black-Scholes; công thức Black-Scholes |
| 11 | option Greeks; implied volatility; local volatility | các hệ số Hy Lạp của quyền chọn; độ biến động ngụ ý; độ biến động địa phương |
| 12 | Itô diffusion; generator of a diffusion; Feynman-Kac formula | khuếch tán Itô; toán tử sinh của một quá trình khuếch tán; công thức Feynman-Kac |
| 12 | exit time; Feller semigroup; transition density | thời điểm thoát; nửa nhóm Feller; mật độ chuyển tiếp |
| 12 | Langevin diffusion; time reversal of a diffusion; score-based diffusion model | khuếch tán Langevin; phép đảo thời gian của một quá trình khuếch tán; mô hình khuếch tán dựa trên hàm điểm |

Volumes named in the front and back matter: P11 Phương trình đạo hàm riêng ngẫu nhiên; P12 Tiến hóa Schramm-Loewner và hấp dẫn lượng tử Liouville; C22 Toán tài chính; C35 Tính bất định của mô hình và độ biến động gồ ghề; C24 Lý thuyết điều khiển; N35 Trò chơi trường trung bình; N22 Phương trình tiến hóa; N21 Vận tải tối ưu; P10 Thấm và các mô hình lưới; P8 Xác suất nhiều chiều; N9 Phương trình đạo hàm riêng; C36 Toán học của tiến hóa; C23 Toán sinh học.

### 5.40 Information theory (P5)

These words were decided from the plan (docs/plan/78_p5.md) and compared with the registry and with the Vietnamese pages of D5, D7, D12, P1, P2, P3, P8, C4, C6 and N16. They hold for the whole volume. The words of those volumes stay. When a chapter makes a word a registry concept, the registry term rules.

These words have no firm source and wait for a native reader (#2560): typical set, regret, varentropy, expurgation, channel dispersion, polarization, degraded, superposition code, time sharing and test channel. The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| information; bit; law (of a variable) | thông tin; bit; phân phối. Luật stays in names such as luật số lớn |
| entropy; to have n bits of entropy | entropy, never entrôpi or độ hỗn loạn; có entropy bằng n bit |
| chain rule (for entropy, for information) | quy tắc dây chuyền, as in D7 and N16 |
| conditional entropy of X given Y | entropy có điều kiện của $X$ khi biết $Y$, as in D7 |
| divergence of two laws; relative entropy | độ phân kỳ của hai phân phối; entropy tương đối, as in P3, only where the text compares the names. Phân kỳ of a series is another word |
| source; letter; alphabet; word; block | nguồn; chữ cái; bảng chữ cái; từ; khối. Nguồn has no link with điểm đẩy or hố of a flow |
| code; code word; code word length; to encode; to decode | mã; từ mã; độ dài từ mã; mã hóa; giải mã, as in D5 |
| prefix code; uniquely decodable | mã tiền tố, as in D12; giải mã được duy nhất |
| lossless; to compress; compression | không mất mát; nén; phép nén |
| rate (of a code); entropy rate; achievable rate | tốc độ, as in D5; tốc độ entropy; tốc độ đạt được. The rate function of P3 is hàm tốc độ and does not occur here |
| channel; input; output; use of a channel | kênh; đầu vào; đầu ra; lần dùng kênh |
| memoryless; feedback | không nhớ; phản hồi |
| noise; power; signal; band | nhiễu; công suất; tín hiệu; dải tần. Lũy thừa is the power of a number |
| capacity; converse | dung lượng; phần đảo, as in D5. The converse of an implication is mệnh đề đảo |
| weak converse; strong converse | phần đảo yếu; phần đảo mạnh |
| average error; maximal error; error exponent | sai số trung bình; sai số lớn nhất; số mũ sai số |
| sender; receiver; message | bên gửi; bên nhận; thông điệp |
| typical (word, set, pair) | điển hình. Điểm điển hình of N16 is a point of a measure |
| type (of a word); type class | kiểu; lớp kiểu. Phương pháp kiểu is the word of P3 |
| random coding; codebook | mã hóa ngẫu nhiên; bảng mã |
| universal (code) | phổ dụng. Vạn năng stays for the universal machine of F5 |
| redundancy; regret | độ dư thừa; độ hối tiếc |
| parsing; phrase (of a parsing); pointer; window | phép tách từ thành cụm; cụm; con trỏ; cửa sổ |
| stationary; ergodic; irreducible (chain) | dừng; ergodic; tối giản, as in P1 |
| distortion; reproduction letter; quantizer; cell | độ méo; chữ cái tái tạo; bộ lượng tử hóa, as in C6; ô |
| capacity region; corner point; pentagon | miền dung lượng; điểm góc; hình ngũ giác |
| broadcast channel; degraded | kênh quảng bá; suy giảm. Suy biến is degenerate and is not used for it |
| cloud center; satellite | tâm đám mây; vệ tinh |
| water-filling; water level | rót nước, as in C4; mực nước |
| bound (noun); lower bound, upper bound; to bound | cận; cận dưới, cận trên; chặn. Bound is never giới hạn, and chặn is only the verb |
| fair coin; biased coin | đồng xu cân đối; đồng xu lệch |
| shadow (of a set of points); cover (by sets) | hình chiếu; phủ |
| stated without proof; conjecture; open; claimed, not refereed | được phát biểu mà không chứng minh; giả thuyết; mở; được công bố, chưa qua phản biện |
| surprise (of a letter); yes/no question | độ bất ngờ; câu hỏi có/không |
| fair bit; tree of the digits | bit cân đối; cây của các chữ số. A stopping place of the tree is a leaf, lá |
| transfer of mass; doubly stochastic matrix | phép chuyển khối lượng; ma trận ngẫu nhiên kép |
| law concentrated on one letter | phân phối tập trung tại một chữ cái |
| level curve | đường mức |
| condensed form (of a series), over the powers of 2 | dạng thu gọn theo các lũy thừa của $2$ |
| Shannon's four conditions: labels, continuity, more choices, grouping | tên gọi; tính liên tục; nhiều lựa chọn hơn; phép nhóm |
| belief; to believe in a law; price of a belief | niềm tin; tin vào một phân phối; cái giá của một niềm tin |
| doubling (in a bet) | lần gấp đôi |
| mean of the logarithm of a quotient | trung bình của lôgarit của thương. Always name the word trung bình |
| midpoint of two laws; false peak | trung điểm của hai phân phối; đỉnh giả |
| hash; hash value | hàm băm; giá trị băm, as in D12 |
| noisy look at a bit; link of a chain | lần nhìn có nhiễu vào một bit; mắt xích |
| loss of information | sự mất mát thông tin |
| stack; disjoint union; disjoint copy | chồng; hợp rời; bản sao rời nhau |
| increment (of a set function); entropy function; family closed under unions | mức tăng; hàm entropy; họ đóng với phép hợp, as in D7 |
| data file; total weight; ground set | tệp dữ liệu; tổng trọng số; tập nền |
| regular bipartite graph; walk; end (of an edge); loop | đồ thị đều hai phía; hành trình; đầu mút; khuyên |
| fibre (of a projection); free face; Latin square of order $n$ | thớ; mặt tự do; hình vuông Latin cấp $n$ |
| size (of a set, of a class, of a ball) | kích thước, for the number of elements |
| correction term; exponential speed; least number of words | số hạng hiệu chỉnh; tốc độ mũ; số ít nhất các từ |
| index number (of a word in a list) | số thứ tự, never số of the word alone |
| supremum (of a set of numbers); gap (between two rates) | cận trên đúng; khe hở |
| proper start (of a word); parent and child (in a code tree); empty place | đoạn đầu thực sự; nút cha và nút con; chỗ trống |
| rest (in the test of Sardinas and Patterson) | phần dư |
| to join (two letters); piece (of the interval); middle (of a piece) | gộp; đoạn; điểm giữa |
| shift; carry; register; doubling (of the width) | phép dịch; số nhớ; thanh ghi; lần nhân đôi |
| dot and dash (of the Morse code); pause | dấu chấm và dấu gạch; khoảng nghỉ |
| law of the counts; arithmetic coder; test of a package | phân phối của các số đếm; bộ mã hóa số học; phép kiểm thử |
| best input law; test (for a best law); gain (of a step); stopping rule | phân phối đầu vào tốt nhất; phép kiểm tra; mức giảm; quy tắc dừng |
| binary symmetric channel; erasure channel; Z channel | kênh nhị phân đối xứng, as in D5; kênh xóa; kênh Z |
| product channel; channels in parallel; choice between two channels (sum) | kênh tích; các kênh song song; lựa chọn giữa hai kênh (tổng) |
| without feedback; to be confused (two letters) | không có phản hồi; có thể nhầm lẫn với nhau |
| mixture; to hedge; semidefinite program | hỗn hợp; phòng xa; quy hoạch nửa xác định |
| blind guess; estimator; bit error; block error | phép đoán mò; hàm ước lượng, and giá trị ước lượng for its value; sai số bit; sai số khối |
| list of answers; error pattern; channel with memory; maximum likelihood decoder | danh sách câu trả lời; mẫu lỗi; kênh có nhớ; bộ giải mã hợp lý cực đại |
| encoder; decoder; gap (between a rate and the capacity) | bộ mã hóa; bộ giải mã; khe hở |
| coupling; total variation | ghép cặp; biến phân toàn phần |
| joint equipartition; dependence testing bound; sphere packing bound (for the exponent) | tính chất phân hoạch đều đồng thời; cận kiểm định sự phụ thuộc; cận xếp cầu, as in D5 |
| shifted code; coset leader; odds | mã tịnh tiến; đại diện lớp kề; số chênh, as in P2 |
| polar code; lower group, upper group (of the bits); flip (of a bit) | mã phân cực; nhóm dưới, nhóm trên; lần lật |
| source-channel code; separated codes; joint encoder, joint decoder | mã nguồn-kênh; các mã tách rời; bộ mã hóa chung, bộ giải mã chung |
| tame density; piecewise continuous | mật độ thuần (named by the chapter); liên tục từng khúc |
| band; water-filling; water level; dry, wet (of a channel) | dải tần; phép rót nước; mực nước; khô, ngập |
| share of the power; fair signs; decibel | phần công suất; các dấu cân đối; đêxiben |
| body (in space); entropy power; trapezoidal rule | vật thể; công suất entropy; công thức hình thang |
| loss (of a quantizer); cell number; fidelity; slope (of a rate distortion function) | phần hao; số hiệu của ô; độ trung thực; độ dốc |
| generator (of a linear code); excess of a rate; backward channel | từ sinh; phần vượt; kênh ngược |
| adder (channel); clash (of two bits); relay channel; interference channel | kênh cộng; va chạm; kênh chuyển tiếp; kênh giao thoa |
| marginal channel (of a broadcast channel); random bin | kênh biên; ngăn ngẫu nhiên |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | Shannon entropy; bit of information; Gibbs' inequality | entropy Shannon; bit thông tin; bất đẳng thức Gibbs |
| 1 | joint entropy; conditional entropy of a random variable | entropy đồng thời; entropy có điều kiện của biến ngẫu nhiên |
| 1 | chain rule for entropy; grouping rule for entropy | quy tắc dây chuyền cho entropy; quy tắc nhóm cho entropy |
| 2 | divergence of two laws; log sum inequality | độ phân kỳ của hai phân phối; bất đẳng thức tổng lôgarit |
| 2 | mutual information; conditional mutual information | thông tin tương hỗ; thông tin tương hỗ có điều kiện |
| 2 | Markov triple of random variables; data processing inequality; strong data processing inequality | bộ ba Markov của các biến ngẫu nhiên; bất đẳng thức xử lý dữ liệu; bất đẳng thức xử lý dữ liệu mạnh |
| 2 | Stein's lemma for tests; law of maximum entropy; information projection | bổ đề Stein cho kiểm định; phân phối có entropy cực đại; phép chiếu thông tin |
| 3 | submodularity of entropy; Han's inequality; Shearer's inequality | tính dưới môđun của entropy; bất đẳng thức Han; bất đẳng thức Shearer |
| 3 | fractional edge cover; Kahn's bound for independent sets; Brègman's theorem | phủ cạnh phân số; cận Kahn cho tập độc lập; định lý Brègman |
| 3 | entropic Ruzsa distance; non-Shannon inequality | khoảng cách Ruzsa theo entropy; bất đẳng thức không thuộc kiểu Shannon |
| 4 | asymptotic equipartition property; typical set; varentropy | tính chất phân hoạch đều tiệm cận; tập điển hình; phương sai thông tin (varentropy) |
| 4 | type class of a word; entropy rate; ergodic source | lớp kiểu của một từ; tốc độ entropy; nguồn ergodic |
| 5 | uniquely decodable code; McMillan's inequality; Sardinas-Patterson test | mã giải mã được duy nhất; bất đẳng thức McMillan; phép thử Sardinas-Patterson |
| 5 | Shannon code; Shannon-Fano-Elias code; arithmetic code | mã Shannon; mã Shannon-Fano-Elias; mã số học |
| 6 | universal code; regret of a code | mã phổ dụng; độ hối tiếc của một mã |
| 6 | Krichevsky-Trofimov estimator; Lempel-Ziv parsing | ước lượng Krichevsky-Trofimov; phép tách Lempel-Ziv |
| 7 | discrete memoryless channel; channel capacity; Z-channel; symmetric channel | kênh rời rạc không nhớ; dung lượng của kênh; kênh Z; kênh đối xứng |
| 7 | Blahut-Arimoto algorithm; zero-error capacity; redundancy-capacity theorem | thuật toán Blahut-Arimoto; dung lượng không sai số; định lý độ dư thừa và dung lượng |
| 8 | Fano's inequality; Fano's method; channel code; maximal error of a code | bất đẳng thức Fano; phương pháp Fano; mã cho kênh; sai số lớn nhất của một mã |
| 8 | achievable rate; weak converse; strong converse; feedback code | tốc độ đạt được; phần đảo yếu; phần đảo mạnh; mã có phản hồi |
| 9 | jointly typical sequences; random coding; expurgation of a code | các dãy điển hình đồng thời; mã hóa ngẫu nhiên; phép loại bỏ từ mã xấu (expurgation) |
| 9 | information density; channel dispersion; random coding exponent | mật độ thông tin; độ phân tán của kênh; số mũ của mã hóa ngẫu nhiên |
| 9 | channel polarization; source-channel separation | sự phân cực kênh; sự tách mã nguồn và mã kênh |
| 10 | differential entropy; Gaussian channel; power constraint | entropy vi phân; kênh Gauss; ràng buộc công suất |
| 10 | signal-to-noise ratio; entropy power inequality | tỉ số tín hiệu trên nhiễu; bất đẳng thức công suất entropy |
| 11 | distortion function; rate distortion function; test channel | hàm độ méo; hàm tốc độ theo độ méo; kênh thử |
| 11 | distortion typical pair; scalar quantizer | cặp điển hình theo độ méo; bộ lượng tử hóa vô hướng |
| 12 | multiple access channel; capacity region; time sharing; successive decoding | kênh đa truy nhập; miền dung lượng; chia sẻ thời gian; giải mã lần lượt |
| 12 | broadcast channel; degraded broadcast channel; superposition code; Mrs. Gerber's lemma | kênh quảng bá; kênh quảng bá suy giảm; mã chồng chất; bổ đề bà Gerber |

Volumes named in the front and back matter: P2 Thống kê; P3 Lý thuyết xác suất; P7 Thống kê toán học; P8 Xác suất nhiều chiều; P19 Lý thuyết mã hiện đại; D5 Lý thuyết mã; D8 Tổ hợp cộng tính; N16 Lý thuyết ergodic; C9 Mật mã học; C38 Tính toán lượng tử; F5 Tính toán được.

### 5.41 Mathematical statistics (P7)

These words were decided from the plan (docs/plan/79_p7.md) and compared with the registry and with the Vietnamese pages of P2, P3, P8 and C5. They hold for the whole volume. The words of P1, P2, P3, P8, N3, N6 and N7 stay. When a chapter makes a word a registry concept, the registry term rules.

These words have no firm source and wait for a native reader (#2560): ancillary, nuisance parameter, umpu test, similar test, misspecified, pseudo-true parameter, contamination neighbourhood, peeling argument, bracketing number, higher criticism, false discovery proportion and rate, contiguous, superefficient, bowl-shaped, experiment and oracle inequality. The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| sample; sample size; observation; data | mẫu; cỡ mẫu; quan sát; dữ liệu |
| model; parameter; parameter set; to dominate | mô hình; tham số; tập tham số; trội. Mô hình bị trội is a model with one dominating measure |
| estimator; estimate; to estimate | ước lượng for all three. Where a sentence needs the difference: hàm ước lượng for the rule and giá trị ước lượng for the number |
| bias; unbiased; biased | độ chệch; không chệch; chệch |
| sufficient; minimal sufficient; complete (of a statistic) | đủ; đủ cực tiểu; đầy đủ. Đủ and đầy đủ are two words, and the text never exchanges them |
| exponential family; natural parameter; log-normalizer | họ mũ; tham số tự nhiên; lôgarit hằng số chuẩn hóa. All three are words of P2 |
| loss; risk; Bayes risk; worst risk | tổn thất; rủi ro; rủi ro Bayes; rủi ro lớn nhất |
| decision rule; action; admissible; to dominate a rule | quy tắc quyết định; hành động; chấp nhận được; tốt hơn hẳn. Trội stays for measures |
| Bayes rule; Bayes's theorem | quy tắc Bayes; định lý Bayes. The two are never exchanged |
| prior; posterior; least favorable | tiên nghiệm; hậu nghiệm; bất lợi nhất |
| shrinkage; to shrink | sự co; co lại |
| invariant; equivariant; maximal invariant | bất biến; đẳng biến; bất biến cực đại |
| information; information matrix; efficient information | thông tin; ma trận thông tin; thông tin hiệu quả |
| nuisance parameter; parameter of interest | tham số phiền nhiễu; tham số quan tâm |
| lower bound; upper bound; to bound; sharp bound | cận dưới; cận trên; chặn; cận đạt được. Bound is never giới hạn |
| test; size; level; power; power curve | kiểm định; kích thước của kiểm định, as in the registry; mức ý nghĩa; lực; đường cong lực |
| to reject; to accept; critical value; region of rejection | bác bỏ; không bác bỏ; giá trị tới hạn; miền bác bỏ |
| two-sided; one-sided; alternative | hai phía; một phía; giả thuyết đối, as in P2 |
| uniformly most powerful; uniformly most powerful unbiased; most accurate | mạnh nhất đều; không chệch mạnh nhất đều; chính xác nhất đều |
| similar test; Neyman structure | kiểm định đồng dạng; cấu trúc Neyman |
| affinity; Hellinger distance; error exponent | độ tương hợp; khoảng cách Hellinger; số mũ của sai lầm |
| consistent; consistency | vững; tính vững |
| robust; breakdown point; outlier; contamination | bền vững, as in C5; điểm sụp đổ; giá trị ngoại lai; sự nhiễm bẩn. Vững and bền vững are two words |
| misspecified; pseudo-true | đặt sai; giả đúng |
| sandwich (estimator, covariance matrix) | ước lượng sandwich, ma trận hiệp phương sai sandwich, as in P2 |
| influence function; gross error sensitivity | hàm ảnh hưởng; độ nhạy với sai số thô |
| median; trimmed mean; mode | trung vị; trung bình cắt tỉa; mốt |
| delta method; projection; quadratic expansion | phương pháp delta; phép chiếu; khai triển bậc hai |
| limit law; to converge in distribution; bounded in probability | phân phối giới hạn; hội tụ theo phân phối; bị chặn theo xác suất |
| likelihood ratio; score test; degrees of freedom | tỉ số hợp lý; kiểm định theo hàm điểm; bậc tự do |
| class of functions; envelope of a class; bracket; subgraph | lớp hàm; hàm bao của lớp hàm; ngoặc; phần dưới đồ thị |
| empirical process; bridge; equicontinuous | quá trình thực nghiệm; cầu Brown; đồng liên tục |
| peeling; rate; to attain the rate | bóc lớp; tốc độ; đạt tốc độ |
| kernel (of a density estimate, of a U-statistic, of a conditional law) | hạch in all three, as in P2 and P3 |
| bandwidth; curve estimate; density; regression function | độ rộng băng; ước lượng đường cong; mật độ; hàm hồi quy |
| hypercube; word; reduction to a test | siêu lập phương; từ; quy về một kiểm định |
| adaptive; oracle; threshold | thích nghi; oracle, kept with the words người mách nước lý tưởng at its first use; ngưỡng |
| multiple testing; discovery; false discovery; true null | kiểm định bội; phát hiện; phát hiện sai; giả thuyết H_0 đúng. The words giả thuyết không đúng are not used, since they also mean a hypothesis that is false |
| step-up; step-down; positive dependence | bước lên; bước xuống; phụ thuộc dương |
| contiguous; near parameter; local parameter; local alternative | liền kề; tham số gần; tham số địa phương; giả thuyết đối địa phương. Kề nhau stays for vertices |
| experiment; limit experiment; Gaussian shift | thí nghiệm; thí nghiệm giới hạn; phép dịch chuyển Gauss |
| differentiable in quadratic mean; log-likelihood ratio | khả vi theo trung bình bình phương; lôgarit của tỉ số hợp lý |
| regular; superefficient; efficient; efficiency | chính quy; siêu hiệu quả; hiệu quả; tính hiệu quả |
| bowl-shaped; symmetric convex set | hình bát; tập lồi đối xứng |
| stated without proof; open; preprint, not refereed | được phát biểu mà không chứng minh; mở; bản thảo, chưa qua phản biện |
| milestone (of the volume) | cột mốc |
| law; conditional law; null set | phân phối, never luật; phân phối có điều kiện; tập không đáng kể |
| unit mass; mixture; support; closed convex support | khối lượng điểm; hỗn hợp; giá; giá lồi đóng |
| ordered sample; range of a sample; midrange | mẫu đã sắp xếp; khoảng biến thiên; điểm giữa của khoảng biến thiên |
| odds; odds ratio; row sum, column sum | số chênh; tỉ số chênh; tổng hàng, tổng cột |
| goodness-of-fit test | kiểm định độ phù hợp |
| nonrandomized rule; rule with constant risk; inadmissible | quy tắc không ngẫu nhiên hóa; quy tắc có rủi ro hằng; không chấp nhận được |
| Bayes for the prior π; posterior loss; uniform prior | quy tắc Bayes đối với π; tổn thất hậu nghiệm; tiên nghiệm đều |
| squared loss; absolute loss; total squared error | tổn thất bình phương; tổn thất tuyệt đối; tổng sai số bình phương |
| positive part (of the James-Stein rule); shrunken value | phần dương; giá trị đã co lại |
| location family; repeated play; round | họ vị trí; chơi lặp lại; vòng |
| information conditions; score of a statistic | các điều kiện thông tin; hàm điểm của một thống kê |
| best unbiased at a point; efficient (attains the bound) | không chệch tốt nhất tại điểm đó; hiệu quả |
| foot of the perpendicular; zero estimator | chân đường vuông góc; ước lượng không chệch của số 0 |
| difference quotient; central difference | tỉ số sai phân; sai phân trung tâm |
| dominating integrable function; chi-squared distance | hàm khả tích trội; khoảng cách khi bình phương |
| cosine prior; information in the prior | tiên nghiệm cosin; thông tin trong tiên nghiệm |
| Gini's mean difference; signed-rank statistic; degenerate | độ sai khác trung bình Gini; thống kê hạng có dấu; suy biến |
| batch; mean squares; balanced one-way layout | lô; các bình phương trung bình; mô hình một nhân tố cân bằng |
| restricted maximum likelihood (REML) | hợp lý cực đại hạn chế, with the English at its first use; waits for a native reader (#2560) |
| shape; scale; trigamma function; jackknife | tham số hình dạng; tham số tỉ lệ; hàm trigamma; phương pháp jackknife |
| draws (of a simulation); log-density | giá trị rút; lôgarit của mật độ |
| atom; share (of a sample); block; overlap (of two densities) | nguyên tử; tỉ lệ; đoạn; phần chung |
| cut; window (of accepted values); draw at the cut | ngưỡng; cửa sổ; rút thăm. Rút thăm is the random choice of the test at its cut |
| quantile function; failure rate; control batch | hàm phân vị; tần suất hỏng; đối chứng |
| orbit; almost invariant; amenable group | quỹ đạo; hầu bất biến; nhóm amenable, which has no firm Vietnamese word (#2560) |
| Pratt's identity; reflection; affine function | đồng nhất thức Pratt; phép phản xạ; hàm afin |
| highest point (of a criterion); zero (of a function); solution (of an equation) | điểm cao nhất; không điểm; nghiệm |
| clipped; iteratively reweighted least squares; check function | bị cắt; bình phương tối thiểu có trọng số lặp; hàm kiểm tra, with the English at the first use of the last two |
| heavy tails; price of protection; block | đuôi nặng; chi phí của sự bảo vệ; khối, for the median of means |
| function that gives the rank scores; near maximizer; slope function | hàm tạo điểm số; điểm gần cực đại; hàm hệ số góc |
| drop (of a statistic from one model to another); null space; divisor | mức giảm; không gian null; số chia |
| coverage error; equal tails; Cramér's condition | sai số phủ; hai đuôi bằng nhau; điều kiện Cramér |
| supremum; VC dimension; to shatter | cận trên đúng; số chiều VC, as in P8; tách hoàn toàn |
| maximal inequality; ends of a bracket; truncation | bất đẳng thức cực đại; hai đầu của ngoặc; phép cắt cụt, as in P3 |
| shell (of a peeling argument); separated maximum | lớp vỏ; cực đại tách biệt |
| differentiable tangentially to a subspace | khả vi theo phương tiếp xúc với một không gian con |
| mean integrated squared error; bump, hollow; tent function | sai số bình phương tích phân trung bình; bướu, chỗ trũng; hàm hình lều |
| sequence model; soft threshold, hard threshold; median of means | mô hình dãy; ngưỡng mềm, ngưỡng cứng; trung vị của các trung bình |
| oracle, a person who gives hints; contraction (of a divergence) | người mách nước lý tưởng; sự co |
| privacy level; private answer, public answer; histogram | mức riêng tư; câu trả lời riêng tư, câu trả lời công khai; biểu đồ tần số ghép nhóm |
| closure principle; adjusted p-value; test on the maximum; permutation test | nguyên lý bao đóng; giá trị p hiệu chỉnh; kiểm định theo giá trị lớn nhất; kiểm định hoán vị |
| true share (of the false results); marginal rate, tail rate, local rate; empirical null | tỉ phần thật; tỉ lệ biên, tỉ lệ ở đuôi, tỉ lệ địa phương; phân phối quy chiếu thực nghiệm |
| simple selection rule; detection boundary; common factor | quy tắc chọn đơn giản; biên phát hiện; nhân tố chung |
| e-value; online testing; knockoff method | giá trị e; kiểm định trực tuyến; phương pháp knockoff |
| pooled variance; signed square root; compact support | phương sai gộp; căn bậc hai có dấu; giá compact |
| shift (of a law); simulated sample; most powerful test | độ dịch chuyển; mẫu mô phỏng; kiểm định mạnh nhất |
| wrong model; good center (of a posterior); inner point | mô hình sai; tâm tốt; điểm trong |
| Bayes factor; random walk; proportion of accepted steps | hệ số Bayes; bước ngẫu nhiên; tỉ lệ bước được chấp nhận |
| common limit law; error times $\sqrt n$; lower envelope of a loss | phân phối giới hạn chung; sai số đã nhân với $\sqrt n$; bao dưới của hàm tổn thất |
| normal shift; curve of laws; real-valued target | phép dịch chuyển chuẩn; đường cong gồm các phân phối; đích nhận giá trị thực |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | dominated model; minimal sufficient statistic; Halmos-Savage lemma | mô hình bị trội; thống kê đủ cực tiểu; bổ đề Halmos-Savage |
| 1 | natural parameter space; exponential family of full rank | không gian tham số tự nhiên; họ mũ đủ hạng |
| 1 | curved exponential family; mean map; boundedly complete statistic | họ mũ cong; ánh xạ trung bình; thống kê đầy đủ bị chặn |
| 1 | Bahadur's theorem; ancillary statistic; Basu's theorem | định lý Bahadur; thống kê phụ trợ; định lý Basu |
| 1 | Pitman-Koopman-Darmois theorem | định lý Pitman-Koopman-Darmois |
| 2 | statistical decision problem; decision rule; risk function | bài toán quyết định thống kê; quy tắc quyết định; hàm rủi ro |
| 2 | randomized decision rule; admissible rule; minimax rule | quy tắc quyết định ngẫu nhiên hóa; quy tắc chấp nhận được; quy tắc minimax |
| 2 | least favorable prior; risk set; Bayes rule | tiên nghiệm bất lợi nhất; tập rủi ro; quy tắc Bayes |
| 2 | generalized Bayes rule; complete class; Blyth's method | quy tắc Bayes suy rộng; lớp đầy đủ; phương pháp Blyth |
| 2 | Stein's identity; James-Stein estimator; shrinkage estimator | đồng nhất thức Stein; ước lượng James-Stein; ước lượng co |
| 2 | equivariant estimator; Pitman estimator | ước lượng đẳng biến; ước lượng Pitman |
| 3 | unbiased estimator of zero; nuisance parameter | ước lượng không chệch của số 0; tham số phiền nhiễu |
| 3 | efficient information; Hammersley-Chapman-Robbins bound; van Trees inequality | thông tin hiệu quả; cận Hammersley-Chapman-Robbins; bất đẳng thức van Trees |
| 3 | U-statistic; kernel of a U-statistic; random effects model | thống kê U; hạch của thống kê U; mô hình hiệu ứng ngẫu nhiên |
| 3 | variance component | thành phần phương sai |
| 4 | generalized Neyman-Pearson lemma; unbiased test; uniformly most powerful unbiased test | bổ đề Neyman-Pearson suy rộng; kiểm định không chệch; kiểm định không chệch mạnh nhất đều |
| 4 | similar test; Neyman structure; conditional test | kiểm định đồng dạng; cấu trúc Neyman; kiểm định có điều kiện |
| 4 | maximal invariant; invariant test; uniformly most accurate confidence set | bất biến cực đại; kiểm định bất biến; tập tin cậy chính xác nhất đều |
| 4 | Hellinger distance; affinity | khoảng cách Hellinger; độ tương hợp |
| 5 | Z-estimator; estimating equation; pseudo-true parameter | ước lượng Z; phương trình ước lượng; tham số giả đúng |
| 5 | misspecified model; Wald's consistency theorem; one-step estimator | mô hình đặt sai; định lý vững của Wald; ước lượng một bước |
| 5 | influence function; gross error sensitivity; contamination neighbourhood | hàm ảnh hưởng; độ nhạy với sai số thô; lân cận nhiễm bẩn |
| 5 | Huber's minimax theorem; median of means; Catoni's estimator | định lý minimax của Huber; trung vị của các trung bình; ước lượng Catoni |
| 6 | multivariate delta method; second-order delta method; Bahadur representation | phương pháp delta nhiều biến; phương pháp delta bậc hai; biểu diễn Bahadur |
| 6 | asymptotically linear estimator; Hájek projection; linear rank statistic | ước lượng tuyến tính tiệm cận; phép chiếu Hájek; thống kê hạng tuyến tính |
| 6 | Wald test; score test; chi-bar-squared distribution | kiểm định Wald; kiểm định theo hàm điểm; phân phối khi bình phương trộn |
| 6 | consistency of the bootstrap; Edgeworth expansion | tính vững của bootstrap; khai triển Edgeworth |
| 7 | Glivenko-Cantelli class; Donsker class; envelope of a class | lớp Glivenko-Cantelli; lớp Donsker; hàm bao của lớp hàm |
| 7 | bracketing number; uniform entropy condition; asymptotically equicontinuous process | số ngoặc; điều kiện entropy đều; quá trình đồng liên tục tiệm cận |
| 7 | weak convergence in a space of bounded functions; P-bridge; Kolmogorov distribution | hội tụ yếu trong không gian các hàm bị chặn; cầu Brown theo P; phân phối Kolmogorov |
| 7 | Hadamard derivative; functional delta method; quantile process | đạo hàm Hadamard; phương pháp delta phiếm hàm; quá trình phân vị |
| 7 | peeling argument; cube-root asymptotics | phép bóc lớp; tiệm cận căn bậc ba |
| 8 | minimax risk; minimax rate; Hölder class | rủi ro minimax; tốc độ minimax; lớp Hölder |
| 8 | kernel of order m; local polynomial estimator; Le Cam's two-point method | hạch bậc m; ước lượng đa thức địa phương; phương pháp hai điểm của Le Cam |
| 8 | Varshamov-Gilbert lemma; Assouad's lemma | bổ đề Varshamov-Gilbert; bổ đề Assouad |
| 8 | Sobolev ellipsoid; orthogonal series estimator; Pinsker's constant | ellipsoid Sobolev; ước lượng bằng chuỗi trực giao; hằng số Pinsker |
| 8 | oracle inequality; adaptive estimator; local differential privacy | bất đẳng thức oracle; ước lượng thích nghi; tính riêng tư vi phân địa phương |
| 8 | randomized response | trả lời ngẫu nhiên hóa |
| 9 | closed testing principle; Simes inequality; step-up procedure | nguyên lý kiểm định đóng; bất đẳng thức Simes; thủ tục bước lên |
| 9 | Hochberg's procedure; false discovery proportion; false discovery rate | thủ tục Hochberg; tỉ lệ phát hiện sai; tỉ lệ phát hiện sai kỳ vọng |
| 9 | Benjamini-Hochberg procedure; positive regression dependence; Benjamini-Yekutieli procedure | thủ tục Benjamini-Hochberg; phụ thuộc hồi quy dương; thủ tục Benjamini-Yekutieli |
| 9 | Storey's procedure; two-groups model; local false discovery rate | thủ tục Storey; mô hình hai nhóm; tỉ lệ phát hiện sai địa phương |
| 9 | higher criticism; false coverage rate | thống kê higher criticism; tỉ lệ phủ sai |
| 10 | statistical experiment; contiguous; Le Cam's first lemma | thí nghiệm thống kê; liền kề; bổ đề thứ nhất của Le Cam |
| 10 | Le Cam's third lemma; differentiable in quadratic mean; local asymptotic normality | bổ đề thứ ba của Le Cam; khả vi theo trung bình bình phương; tính chuẩn tiệm cận địa phương |
| 10 | local alternative; asymptotic power function; Gaussian shift experiment | giả thuyết đối địa phương; hàm lực tiệm cận; thí nghiệm dịch chuyển Gauss |
| 10 | limit experiment; asymptotic representation theorem | thí nghiệm giới hạn; định lý biểu diễn tiệm cận |
| 11 | posterior consistency; Kullback-Leibler neighbourhood; Bernstein-von Mises theorem | tính vững của hậu nghiệm; lân cận Kullback-Leibler; định lý Bernstein-von Mises |
| 11 | tests with exponentially small errors; Laplace approximation of the evidence | kiểm định có sai lầm nhỏ theo hàm mũ; xấp xỉ Laplace của bằng chứng |
| 12 | superefficient estimator; Hodges's estimator; regular estimator | ước lượng siêu hiệu quả; ước lượng Hodges; ước lượng chính quy |
| 12 | Hájek-Le Cam convolution theorem; bowl-shaped loss; Anderson's lemma | định lý tích chập Hájek-Le Cam; hàm tổn thất hình bát; bổ đề Anderson |
| 12 | local asymptotic minimax theorem; efficient influence function; efficient score | định lý minimax tiệm cận địa phương; hàm ảnh hưởng hiệu quả; hàm điểm hiệu quả |
| 12 | asymptotically efficient estimator | ước lượng hiệu quả tiệm cận |

Volumes named in the front and back matter: Thống kê (P2), Lý thuyết xác suất (P3), Quá trình ngẫu nhiên (P4), Lý thuyết thông tin (P5), Xác suất nhiều chiều (P8), Thống kê nhiều chiều (P15), Suy luận nhân quả (P16), Bayes phi tham số (P17), Suy luận không giả định phân phối (P18).

### 5.42 Monoidal categories (F14)

These words were decided from the plan (docs/plan/80_f14.md) and compared with the registry and with the Vietnamese pages of F6, A6 and A8. They hold for the whole volume. The words of F6 (section 5.6), A2, A3, A6, A8, A9, A10 and G12 stay. When a chapter makes a word a registry concept, the registry term rules.

The Vietnamese literature that was found has đại số Hopf, đối đại số, song đại số, đối môđun, đối đơn vị, lược đồ nhóm, phạm trù monoidal bện and the name định lý cơ bản cho các đối đại số. No Vietnamese text with a word for the braid group was found: nhóm bện is the word of F6 Chapter 10, and it agrees with phạm trù monoidal bện, so it stays. The variant nhóm bím is not used.

These words have no firm source and wait for a native reader (#2560): associahedron, group-like element, antipode, pivotal, integral in a Hopf algebra, tensored and cotensored, profunctor, semisimplification, negligible morphism, fibre functor, moderate growth and super group. The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| monoidal product; tensor product | tích monoidal in a general category; tích tensor for vector spaces, modules and representations |
| strict; strong; lax; oplax (monoidal functor) | ngặt; mạnh; lỏng; đối lỏng. Chặt is not used for strict |
| associator; left, right unitor | phép kết hợp; phép đơn vị trái, phải, as in F6. Hiệu kết hợp is the associator of an algebra in A10 |
| coherence; coherent sheaf | tính nhất quán; bó mạch lạc, as in G13 |
| string diagram; strand; box; wire | biểu đồ dây; sợi; hộp; dây. Dây chuyền and dây nghiệm are chains and root strings in A6 and A9 |
| diagram (of a category); plane diagram | biểu đồ; biểu đồ trên mặt phẳng |
| layer; height; interchange move | tầng; độ cao; bước hoán đổi, from luật hoán đổi of F6 |
| to pull straight; cup; cap; snake equations | kéo thẳng; quai dưới; quai trên; các đẳng thức con rắn. Bổ đề con rắn stays for the lemma of A6 |
| braiding; symmetry; braid; braid group | phép bện; phép đối xứng; bện; nhóm bện. A wreath product is tích bện in A10, and the text of F14 does not use it |
| crossing; over, under; hexagon | chỗ giao cắt; trên, dưới; lục giác |
| dual object; dual space; dual representation | vật đối ngẫu; không gian đối ngẫu; biểu diễn đối ngẫu, as in A8 |
| left dual, right dual | đối ngẫu trái, đối ngẫu phải; the convention of side is said at the definition, because books differ |
| rigid; pivotal; spherical | cứng; pivotal, not translated; cầu |
| trace; dimension; quantum dimension | vết; số chiều; số chiều lượng tử |
| comultiplication; counit; coproduct of objects | phép đối nhân; đối đơn vị; đối tích. Some Vietnamese texts say đối tích for the comultiplication, and F14 does not |
| antipode; antipodal | ánh xạ đối cực; xuyên tâm đối, as in G4. The two words never meet |
| convolution (of linear maps; of functors) | tích chập; tích chập Day |
| end; coend; wedge, cowedge | mút; đối mút; nêm, đối nêm, as in F6 Chapter 11 |
| enriched; weighted; tensored; cotensored | làm giàu; có trọng; có tensor; có đối tensor. Trọng is the weight of a representation too, and the two never meet in one chapter |
| unit object; unit of an adjunction; unit of an algebra | vật đơn vị; đơn vị của phép liên hợp; đơn vị của đại số |
| scalar; grouplike; primitive | vô hướng; kiểu nhóm; nguyên thủy |
| Hopf algebra; Hopf module; Hopf map | đại số Hopf; môđun Hopf; ánh xạ Hopf |
| integral (in a Hopf algebra) | tích phân trong đại số Hopf. The words trong đại số Hopf stay where an integral of analysis is near |
| representation; to represent a functor; presentation | biểu diễn; biểu diễn một hàm tử; trình bày, section 5.21 |
| affine; scheme; group scheme | afin; lược đồ; lược đồ nhóm. Affin and affine are not used |
| faithfully flat; closed subgroup scheme; torsor | phẳng trung thành; lược đồ nhóm con đóng; torsor |
| super vector space; even, odd; sign rule | siêu không gian vectơ; chẵn, lẻ; quy tắc dấu |
| Schur functor; Young diagram; hook length | hàm tử Schur; biểu đồ Young; độ dài móc, as in A8 |
| negligible (morphism) | không đáng kể, the word of C9 for a function. The meanings have no link |
| idempotent; split; Karoubi envelope | lũy đẳng; chẻ ra; bao Karoubi |
| characteristic; character | đặc số; đặc trưng |
| stated without proof; conjecture; open; claimed, not refereed | được phát biểu mà không chứng minh; giả thuyết; mở; được công bố, chưa qua phản biện |
| coefficient map; group algebra; adjugate | ánh xạ hệ số; đại số nhóm; ma trận phụ hợp |
| symmetric fibre functor; twisted fibre functor | hàm tử thớ đối xứng; hàm tử thớ xoắn |
| conjugate representation; minus part, plus part | biểu diễn liên hợp; phần trừ, phần cộng |
| Hopf ideal; closed embedding; quotient map (of group schemes) | iđêan Hopf; phép nhúng đóng; ánh xạ thương |
| constant group scheme; additive group; multiplicative group | lược đồ nhóm hằng; nhóm cộng tính; nhóm nhân tính |
| algebra of functions on a group; faithful representation | đại số các hàm trên một nhóm; biểu diễn trung thành |
| limit of algebraic groups; directed union; affine gerbe | giới hạn của các nhóm đại số; hợp có hướng; gerbe afin |
| unipotent map; unipotent part; semisimple part | ánh xạ lũy đơn; phần lũy đơn; phần nửa đơn |
| antisymmetrizer; exterior square; odd line | toán tử phản đối xứng hóa; bình phương ngoài; đường thẳng lẻ |
| complex conjugation; complexification; trivial homomorphism | phép liên hợp phức; phức hóa; đồng cấu tầm thường |
| partition diagram; coloring and pattern (of points) | biểu đồ phân hoạch; cách tô màu và mẫu |
| strand (of a permutation diagram); to close a strand; closed loop | sợi; khép sợi; vòng khép kín |
| content (of a box); hook length; Jucys-Murphy element | nội dung của ô; độ dài móc; phần tử Jucys-Murphy |
| super space; super group; to kill (of a functor) | siêu không gian; siêu nhóm; triệt tiêu |
| symmetric fusion category; Frobenius condition | phạm trù hợp nhất đối xứng; điều kiện Frobenius |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | monoidal natural transformation; oplax monoidal functor; monoidal equivalence | phép biến đổi tự nhiên monoidal; hàm tử monoidal đối lỏng; tương đương monoidal |
| 1 | linear monoidal category; Eckmann-Hilton argument | phạm trù monoidal tuyến tính; lập luận Eckmann-Hilton |
| 1 | 3-cocycle of a group; scalar of a monoidal category | 3-đối chu trình của nhóm; vô hướng của phạm trù monoidal |
| 2 | strict monoidal category; free monoidal category; formal diagram | phạm trù monoidal ngặt; phạm trù monoidal tự do; biểu đồ hình thức |
| 2 | strictification; associahedron | phép ngặt hóa; đa diện kết hợp (associahedron) |
| 3 | monoidal signature; string diagram | bộ ký hiệu monoidal; biểu đồ dây |
| 3 | interchange move; progressive plane graph | bước hoán đổi; đồ thị phẳng tiến |
| 3 | bracketed word; bracketed form (of a layer); bracketed composite | từ có dấu ngoặc; dạng có dấu ngoặc; hợp thành có dấu ngoặc. In Chapter 3 từ alone is a word without brackets |
| 3 | assignment (of a signature); parallel diagrams; connected diagram | phép gán; biểu đồ song song; biểu đồ liên thông |
| 3 | exchange lemma; shuffle; mirror image; picture upside down | bổ đề hoán đổi; cách trộn; ảnh gương; hình lộn ngược |
| 3 | labelling; deformation; region (of a picture) | cách gán nhãn; phép biến dạng; miền |
| 3 | zigzag equation; bent strand; turn | đẳng thức zigzag; sợi uốn cong; chỗ quay. Đẳng thức tam giác stays the name of F6 |
| 3 | mate (of a natural transformation); whiskering | đối tác (mate), and the two together một cặp đôi (mates), as in Chapter 1; phép thêm một sợi ở bên cạnh (whiskering). No firm source, both wait for a native reader (#2560) |
| 4 | module over a monoid object; comonoid object; coalgebra | môđun trên một vật vị nhóm; vật đối vị nhóm; đối đại số |
| 4 | Sweedler notation; convolution of linear maps | ký hiệu Sweedler; tích chập của các ánh xạ tuyến tính |
| 4 | group-like element; primitive element of a coalgebra | phần tử kiểu nhóm; phần tử nguyên thủy của đối đại số |
| 4 | bialgebra; Hopf algebra; antipode of a Hopf algebra; Hopf monoid | song đại số; đại số Hopf; ánh xạ đối cực của đại số Hopf; vị nhóm Hopf |
| 4 | Taft algebra; Frobenius algebra | đại số Taft; đại số Frobenius |
| 4 | coproduct (of a coalgebra); coassociative; cocommutative | phép đối nhân; có tính đối kết hợp (luật đối kết hợp); đối giao hoán |
| 4 | Sweedler's algebra; Frobenius form; Frobenius monoid | đại số Sweedler; dạng Frobenius; vị nhóm Frobenius |
| 4 | group object; shear map; divided powers; monoid algebra | vật nhóm; ánh xạ trượt; lũy thừa chia; đại số vị nhóm |
| 5 | braided monoidal functor; Yang-Baxter equation; bicharacter of an abelian group | hàm tử monoidal bện; phương trình Yang-Baxter; song đặc trưng của nhóm abel |
| 5 | braid group; braid category; super vector space | nhóm bện; phạm trù các bện; siêu không gian vectơ |
| 5 | commutative monoid object; Markov category; Drinfeld center | vật vị nhóm giao hoán; phạm trù Markov; tâm Drinfeld |
| 5 | swap, to exchange; double crossing; to cross over; in front, behind | phép đổi chỗ, đổi chỗ; chỗ giao cắt làm hai lần; đi qua phía trên; phía trước, phía sau. Hoán đổi stays the word for the interchange law |
| 5 | braid relations; exponent sum; coloured braid; formal composite | các quan hệ bện; tổng số mũ; bện có màu; hợp thành hình thức |
| 5 | loop (Artin action); base point; faithful action; braided equivalence | vòng dây; điểm gốc; tác động trung thành; tương đương bện |
| 5 | categorical product; copy map, delete map; deterministic morphism | một tích trong phạm trù; ánh xạ sao chép, ánh xạ xóa; cấu xạ tất định |
| 5 | half braiding; coset; centralizer | nửa phép bện; lớp kề; tâm hóa tử, as in A3 |
| 6 | dual object; rigid category; tensor category | vật đối ngẫu; phạm trù cứng; phạm trù tensor |
| 6 | compact closed category; invertible object | phạm trù đóng compact; vật khả nghịch |
| 6 | pivotal category; spherical category | phạm trù pivotal; phạm trù cầu |
| 6 | categorical trace; categorical dimension; Temperley-Lieb category | vết phạm trù; số chiều phạm trù; phạm trù Temperley-Lieb |
| 6 | planar matching; normal word; block (of a word); dualizable (object, module) | cặp ghép phẳng, with cặp ghép as in C4; từ dạng chuẩn, as dạng chuẩn in Chapter 2, since chuẩn tắc is also canonical; khối; có đối ngẫu, and môđun có đối ngẫu for a dualizable module |
| 6 | teleportation; quantum bit; shared pair | viễn tải lượng tử, no firm source, waits for a native reader (#2560); qubit; cặp hạt chung |
| 6 | exact pairing (Mathlib); subfactor | ghép cặp chính xác (exact pairing); nhân tử con (subfactor), both no firm source, the English word stays in brackets (#2560) |
| 6 | projective generator; generator (of a category, of an algebra) | vật sinh xạ ảnh; vật sinh for an object, phần tử sinh for an element |
| 6 | closed loop, loop; circle (of a matching); nested | vòng khép kín, vòng; đường tròn; lồng nhau, lồng vào nhau |
| 6 | converse relation; chain of subobjects; cyclic permutation | quan hệ ngược; xích các vật con, as xích in A2; hoán vị vòng quanh |
| 6 | upper point, lower point; upper arc, lower arc; partner (of a point) | điểm trên, điểm dưới; cung trên, cung dưới; điểm được ghép với nó |
| 7 | enriched category; enriched functor; enriched natural transformation | phạm trù làm giàu; hàm tử làm giàu; phép biến đổi tự nhiên làm giàu |
| 7 | change of enrichment; Lawvere metric space | phép đổi phạm trù làm giàu; không gian mêtric Lawvere |
| 7 | tensored category; cotensored category | phạm trù có tensor; phạm trù có đối tensor |
| 7 | weighted limit; Cauchy complete category | giới hạn có trọng; phạm trù đầy đủ Cauchy |
| 7 | $\mathcal{V}$-category; $\mathcal{V}$-functor; $\mathcal{V}$-natural transformation | $\mathcal{V}$-phạm trù; $\mathcal{V}$-hàm tử; phép biến đổi $\mathcal{V}$-tự nhiên |
| 7 | base; change of base | cơ sở; đổi cơ sở, phép đổi cơ sở |
| 7 | tensor, cotensor (of an object $b$ with $X$); transformation of shape $X$ | tensor, đối tensor của $b$ với $X$; phép biến đổi có hình dạng $X$ |
| 7 | weight; $\phi$-cone; allowance (of a weight, in distances) | trọng; $\phi$-nón; phần miễn phí |
| 7 | conical limit; conical product; conical equalizer | giới hạn theo nón, and at the definition giới hạn theo nón (conical limit); tích theo nón; bộ cân bằng theo nón. No firm source, waits for a native reader (#2560) |
| 7 | adjoint pair (on a space); to represent a pair; Cauchy completeness | cặp liên hợp; biểu diễn một cặp; tính đầy đủ Cauchy |
| 7 | non-expanding map; one-way line; fully faithful (enriched functor) | ánh xạ không giãn; đường thẳng một chiều; đầy đủ và trung thành |
| 7 | truth value; reach (a change of base) | giá trị chân lý; khả năng đi đến |
| 8 | co-Yoneda lemma; tensor product of functors | bổ đề đối Yoneda; tích tensor của các hàm tử |
| 8 | profunctor; Karoubi envelope; Day convolution | profunctor; bao Karoubi; tích chập Day |
| 8 | splitting (of an idempotent); copower; to glue, gluing rule | cách chẻ, and the verb chẻ ra; đối tích của các bản sao; dán, quy tắc dán |
| 8 | wedge condition; Fubini's theorem (for ends); universal map | điều kiện nêm, điều kiện đối nêm; định lý Fubini; ánh xạ phổ dụng |
| 8 | bimodule; adjoint pair (of profunctors); matrix units | song môđun; cặp profunctor liên hợp; ma trận đơn vị cơ sở, as in A2 |
| 8 | species; relabelling; fixed point; permutation with no fixed point | loài, and at the definition loài (species); phép đổi nhãn; điểm bất động; hoán vị không có điểm bất động |
| 8 | graded monoid; power series; internal hom | vị nhóm phân bậc; chuỗi lũy thừa; hom trong |
| 8 | rooted tree; forest; block (of a partition) | cây có gốc; rừng; khối. Profunctor and loài have no firm source and wait for a native reader |
| 9 | comodule; subcoalgebra; fundamental theorem of coalgebras | đối môđun; đối đại số con; định lý cơ bản về đối đại số |
| 9 | representation ring; Hopf module; integral in a Hopf algebra | vành biểu diễn; môđun Hopf; tích phân trong đại số Hopf |
| 9 | quasitriangular Hopf algebra; universal R-matrix | đại số Hopf tựa tam giác; R-ma trận phổ dụng |
| 9 | subcomodule; dual algebra; coinvariants | đối môđun con; đại số đối ngẫu; phần tử đối bất biến |
| 9 | left, right integral; unimodular | tích phân trái, phải; unimodula |
| 9 | opposite coproduct; triangular, quasitriangular; flip | phép đối nhân ngược; tam giác, tựa tam giác; phép đổi chỗ |
| 9 | fusion rules; isocategorical groups; sign representation | quy tắc hợp nhất; các nhóm đẳng phạm trù; biểu diễn dấu |
| 9 | loop (of a graph); closed loop (in a string diagram); coherence laws | khuyên; vòng khép kín; luật nhất quán |
| 10 | fibre functor; Tannaka reconstruction; tensor automorphism | hàm tử thớ; phép dựng lại Tannaka; tự đẳng cấu tensor |
| 11 | affine group scheme; diagonalizable group scheme | lược đồ nhóm afin; lược đồ nhóm chéo hóa được |
| 11 | neutral Tannakian category; Tannakian category; tensor generator | phạm trù Tannaka trung hòa; phạm trù Tannaka; vật sinh tensor |
| 12 | Schur functor; moderate growth; affine super group scheme | hàm tử Schur; tăng trưởng vừa phải; siêu lược đồ nhóm afin |
| 12 | Deligne category; tensor ideal; negligible morphism | phạm trù Deligne; iđêan tensor; cấu xạ không đáng kể |
| 12 | semisimplification; Verlinde category | phép nửa đơn hóa; phạm trù Verlinde |

Words of the running text:

| English | Vietnamese |
|---|---|
| pentagon; triangle; naturality square | ngũ giác; tam giác; hình vuông tự nhiên |
| bracketing; normal form; rewriting | cách đặt dấu ngoặc; dạng chuẩn; viết lại |
| full twist; pure braid; permutation of a braid | vòng xoắn đầy đủ; bện thuần; hoán vị của một bện |
| evaluation; coevaluation; partial trace | phép lấy giá trị; phép đối lấy giá trị; vết riêng phần |
| hom object; underlying category; self-enrichment | vật hom; phạm trù nền; phép tự làm giàu |
| coaction; matrix coefficient; regular comodule | đối tác động; hệ số ma trận; đối môđun chính quy |
| functor of points; algebraic matrix group; pro-algebraic group | hàm tử điểm; nhóm ma trận đại số; nhóm đại số xạ ảnh (pro-algebraic) |
| length of an object; subquotient; symmetric power; exterior power | độ dài của một vật; thương con; lũy thừa đối xứng; lũy thừa ngoài |
| fusion category; modular category; quantum group; knot | phạm trù hợp nhất; phạm trù modula; nhóm lượng tử; nút |
| mates (under an adjunction); transpose | cặp đôi; chuyển vị |
| coboundary; normalized cocycle; transport of structure | đối bờ; đối chu trình chuẩn hóa; chuyển cấu trúc |
| graded vector space; degree; carry (of an addition) | không gian vectơ phân bậc; bậc; số nhớ |
| skeleton; skeletal category; opposite category | khung; phạm trù khung; phạm trù đối |
| quasi-inverse of an equivalence | tựa nghịch đảo; F6 also has tương đương nghịch đảo |
| route in a diagram; point, edge, face of a graph | đường đi; đỉnh, cạnh, mặt |
| word; letter; plain word; empty word; mixed word; expansion | từ; chữ; dãy chữ; dãy rỗng; từ hỗn hợp; khai triển. Do not write từ (from) before từ (word): bắt đầu ở từ ... và kết thúc ở từ ... |
| formal expression; formal morphism; measure of a word; step | biểu thức hình thức; cấu xạ hình thức; độ đo của một từ; bước |
| module endofunctor; structure map; value at the unit | tự hàm tử môđun; ánh xạ cấu trúc; giá trị tại vật đơn vị |
| standard map; iterated structure map; exchange map | ánh xạ tiêu chuẩn; ánh xạ cấu trúc lặp; ánh xạ đổi chỗ |
| normalization (a method of proof); proof assistant; tactic | chuẩn hóa; trợ lý chứng minh; chiến thuật |
| square (of a town); one-way street; detour; gap (in a space) | quảng trường; đường một chiều; đường vòng; chỗ trống |

Chapter titles: 1 Phạm trù monoidal từ không gian vectơ, tập hợp và hàm tử; 2 Định lý nhất quán của Mac Lane; 3 Biểu đồ dây và vì sao chúng đúng; 4 Vị nhóm, môđun và đại số Hopf trong một phạm trù monoidal; 5 Phạm trù monoidal bện, phạm trù monoidal đối xứng và nhóm bện; 6 Phạm trù đóng, cứng và pivotal; 7 Phạm trù làm giàu; 8 Mút, đối mút, profunctor và tích chập Day; 9 Phạm trù biểu diễn của nhóm và đại số Hopf; 10 Phép dựng lại Tannaka cho nhóm hữu hạn; 11 Phạm trù Tannaka và phép dựng lại các lược đồ nhóm afin; 12 Định lý Deligne về phạm trù tensor trong đặc số không.

Volumes named in the front and back matter: F10 Lý thuyết topos; F25 Phạm trù tensor; A11 Nhóm đại số; A31 Nhóm lượng tử; G12 Nhóm Lie; G18 Tôpô số chiều thấp; X1 Phạm trù bậc cao; X7 Lý thuyết trường tôpô.

### 5.43 Special functions, asymptotics and approximation (N23)

These words were decided from the plan (docs/plan/81_n23.md) and compared with the registry and with the Vietnamese pages of N1, N3, N4, N5, N7, N8, N12, N13, T3, C1, C4, D1, D2 and P1. They hold for the whole volume. The words of those volumes stay. When a chapter makes a word a registry concept, the registry term rules.

These words have no firm source and wait for a native reader (#2560): slowly decreasing function, division lemma, smooth cutoff sum, optimal truncation, contiguous relation, connection formula, fundamental strip, harmonic sum (of a Mellin transform), strong uniqueness, saturation class and lethargy theorem. The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| special function; elementary function | hàm đặc biệt; hàm sơ cấp |
| asymptotic (formula, expansion, form); asymptotics; f is asymptotic to g | tiệm cận; dáng điệu tiệm cận; $f$ tương đương tiệm cận với $g$. The line that a curve approaches is đường tiệm cận |
| approximation; best approximation; to approximate | xấp xỉ; xấp xỉ tốt nhất, as in N3; xấp xỉ. Phép xấp xỉ is the act |
| summability; summable (by a method); to sum a series | tính khả tổng; khả tổng, as in N8; lấy tổng một chuỗi. Khả tổng Abel and khả tổng Cesàro stand without a preposition |
| summability method; regular (method, matrix) | phương pháp khả tổng; chính quy. Phương pháp lấy tổng is not used |
| divergent series; partial sum; mean | chuỗi phân kỳ; tổng riêng; trung bình |
| Tauberian (theorem, condition) | Tauber, as in N12 and T3: định lý Tauber, điều kiện Tauber |
| kernel | nhân, as in N8 and N13. Hạch is the kernel of a homomorphism, and of machine learning |
| slowly decreasing | giảm chậm |
| division lemma | bổ đề chia |
| translate (of a function); closure | tịnh tiến; bao đóng |
| remainder (of an expansion); error; error bound | số hạng dư; sai số; cận sai số. Phần dư Taylor of N1 stays |
| first omitted term; correction | số hạng bị bỏ đầu tiên; số hạng hiệu chỉnh |
| truncation; optimal truncation | ngắt chuỗi; ngắt tối ưu. |
| cutoff function; smooth cutoff | hàm cắt; hàm cắt trơn |
| scale (of functions) | thang |
| sector; strip; half-plane; cut | hình quạt; dải; nửa mặt phẳng; vết cắt, as in N5 |
| contour; path; loop | chu tuyến, as in N5; đường lấy tích phân; vòng. Đường viền is not used |
| branch; principal branch; principal value (of a power) | nhánh; nhánh chính; giá trị chính, as in N5. Phân nhánh stays for ramified |
| saddle point | điểm yên ngựa, as in N2 and D2 |
| steepest descent; path of steepest descent | đường dốc nhất. Phương pháp đường dốc nhất is a form of gradient descent in C4, so the name in this volume ends with cho tích phân |
| stationary phase; stationary point | pha dừng, as in N13; điểm dừng, as in N1 |
| hypergeometric; confluent | siêu bội, as in P1; hợp lưu. Siêu hình học is not used |
| contiguous relation; connection formula | hệ thức kề; công thức nối |
| parameter; argument (of a function); argument (of a complex number); order (of a Bessel function) | tham số; đối số; acgumen, as in N5; cấp. Bậc is the degree of a polynomial, and the order of a mean or of a differential equation is cấp too |
| zero (of a function); simple zero; interlacing zeros | không điểm, as in N5; không điểm đơn; các không điểm xen kẽ. Nghiệm is a solution of an equation |
| first coefficient (of a polynomial) | hệ số đầu |
| recurrence | hệ thức truy hồi, as in C1 |
| weight; moment | trọng, and hàm trọng as in N13; mômen, as in P1 |
| rule (Gauss rule); node; quadrature | quy tắc; nút; cầu phương, as in C1 |
| generating function; addition theorem | hàm sinh; định lý cộng |
| transform (of a function); inverse transform; inversion | biến đổi; biến đổi ngược; phép nghịch đảo, as in T3 |
| abscissa of convergence | hoành độ hội tụ, as in T3 |
| completely monotone | đơn điệu hoàn toàn |
| fractional (integral) | phân thứ, as in chuyển động Brown phân thứ of P4 |
| operational calculus | phép tính toán tử. Phép tính hàm is the functional calculus of N12 |
| alternation; alternate signs; exchange | luân phiên, as in N3; đổi dấu luân phiên; thay điểm. Định lý luân phiên alone is the theorem of the alternative in C4, so the name here ends with cho không gian Haar |
| strong uniqueness | tính duy nhất mạnh |
| rate (of an approximation); direct theorem; inverse theorem | tốc độ; định lý thuận; định lý ngược |
| smoothness; saturation; lethargy | độ trơn; sự bão hòa; sự hội tụ chậm tùy ý. The first use has the word lethargy |
| bound (noun); lower bound, upper bound; to bound | cận; cận dưới, cận trên; chặn. Bound is never giới hạn, and chặn is only the verb |
| stated without proof; conjecture; claimed, not refereed; preprint | được phát biểu mà không chứng minh; giả thuyết; được công bố, chưa qua phản biện; bản thảo |
| milestone (of the volume) | cột mốc |
| transformed sequence (of a method); null sequence | dãy biến đổi; dãy hội tụ về 0 |
| matrix with finite rows; absolute row sum | ma trận có hàng hữu hạn; tổng tuyệt đối của hàng |
| summation by parts; to telescope | phép lấy tổng từng phần; rút gọn liên tiếp |
| integral form, exponential form (of Borel's method); Euler transform | dạng tích phân, dạng mũ; biến đổi Euler |
| logarithmic mean; time average; weighted mean | trung bình lôgarit; trung bình theo thời gian; trung bình có trọng số |
| two methods agree (on a series) | hai phương pháp cho cùng một tổng |
| shift (the number by which a function is translated) | độ dời. The translated function is tịnh tiến or bản tịnh tiến |
| dominated, monotone convergence theorem; supremum, infimum | định lý hội tụ bị trội, đơn điệu, as in N6; cận trên đúng, cận dưới đúng, as in N1 |
| squarefree | không có ước chính phương, as in T1 |
| zero-free region; free of poles | miền không chứa không điểm, as in T3; không chứa cực điểm |
| jump (of a function); to put a function between two polynomials | bước nhảy; kẹp một hàm giữa hai đa thức |
| dominant solution; recessive solution | nghiệm trội; nghiệm lặn |
| Stokes line; Stokes multiplier; connection constant | đường Stokes; nhân tử Stokes; hằng số liên kết. The connection formula of Chapter 7 is công thức nối |
| beyond all orders (of a scale) | nhỏ hơn mọi bậc của thang |
| loop integral; opening (of a sector) | tích phân trên một vòng; độ mở |
| unit disk with a cut; Riemann surface of the logarithm | đĩa đơn vị có vết cắt; mặt Riemann của lôgarit |
| parabolic cylinder function; tangent function | hàm trụ parabol; hàm tang |
| contraction; fixed point | phép co; điểm bất động, as in N2 |
| difference quotient | tỉ sai phân |
| summation by parts | phép lấy tổng từng phần |
| complementary modulus | môđun bù |
| q-form (of an identity) | dạng q |
| dipole; quadrupole; Radau rule; step function | lưỡng cực; tứ cực; quy tắc Radau; hàm bậc thang |
| choice of a diagonal sequence; square summable sequence; asymptotic form | cách chọn một dãy chéo; dãy bình phương khả tổng; dạng tiệm cận |
| QR iteration, QL iteration; Mehler kernel; gap (of a support); resolution of the degree n | phép lặp QR, phép lặp QL; nhân Mehler; khe hở; độ phân giải của bậc $n$ |
| overtone; mode (of a drum); nodal diameter | họa âm; dạng dao động; đường kính nút |
| forward, backward recurrence; second of arc; eccentricity | truy hồi tiến, truy hồi lùi; giây cung; tâm sai |
| Talbot contour; to sweep across a singular point; slide | đường Talbot; vượt qua một điểm kỳ dị; đường trượt |
| impulse response; unit element; sampling | đáp ứng xung; phần tử đơn vị; lấy mẫu |
| mode; majorant (of a series); divisor function; factor for damping | dạng cơ sở; chuỗi trội; hàm ước số; thừa số làm tắt dần |
| rim (of a disc); wedge; dielectric layer | vành đĩa; góc nhị diện; lớp điện môi |
| leveled error; alternation (the points, the property) | sai số san bằng; bộ điểm luân phiên, sự luân phiên |
| defect; barycentric formula; best in the mean; linkage | số khuyết; công thức trọng tâm; xấp xỉ trung bình tốt nhất; cơ cấu thanh truyền |
| essential supremum; converse theorem of Bernstein; saturation with the order $\varphi_n$ | cận trên đúng cốt yếu; định lý đảo của Bernstein; bão hòa với bậc $\varphi_n$ |
| blocks; pieces; Steklov mean; function with a bounded spectrum; extrapolation | khối; mảnh; trung bình Steklov; hàm có phổ bị chặn; phép ngoại suy |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | log-convex function; Bohr-Mollerup theorem | hàm lồi loga; định lý Bohr-Mollerup |
| 1 | digamma function; polygamma function; Gauss's digamma theorem | hàm digamma; hàm polygamma; định lý Gauss về hàm digamma |
| 1 | Gauss multiplication formula; Dirichlet's simplex integral | công thức nhân Gauss; tích phân Dirichlet trên đơn hình |
| 1 | Hankel contour; incomplete gamma function; error function; Pochhammer symbol | chu tuyến Hankel; hàm gamma không đầy đủ; hàm sai số; ký hiệu Pochhammer |
| 2 | Bernoulli polynomial; Euler-Maclaurin summation; Stirling series | đa thức Bernoulli; phép lấy tổng Euler-Maclaurin; chuỗi Stirling |
| 2 | Binet's function; Abel-Plana formula | hàm Binet; công thức Abel-Plana |
| 3 | summability method; regular summability method; Silverman-Toeplitz theorem | phương pháp khả tổng; phương pháp khả tổng chính quy; định lý Silverman-Toeplitz |
| 3 | Cesàro mean of order k; Borel sum; Euler sum | trung bình Cesàro cấp $k$; tổng Borel; tổng Euler |
| 3 | Nörlund mean; Lambert summability; smooth cutoff sum | trung bình Nörlund; tính khả tổng Lambert; tổng với hàm cắt trơn |
| 4 | Tauberian theorem; slowly decreasing function; Hardy-Littlewood Tauberian theorem | định lý Tauber; hàm giảm chậm; định lý Tauber của Hardy-Littlewood |
| 4 | Wiener's division lemma; Wiener's Tauberian theorem; Pitt's theorem; Wiener-Ikehara theorem | bổ đề chia của Wiener; định lý Tauber của Wiener; định lý Pitt; định lý Wiener-Ikehara |
| 5 | asymptotic scale; asymptotic expansion; Borel-Ritt theorem | thang tiệm cận; khai triển tiệm cận; định lý Borel-Ritt |
| 5 | Watson's lemma; optimal truncation; Stokes phenomenon | bổ đề Watson; ngắt tối ưu; hiện tượng Stokes |
| 6 | Laplace's method; stationary phase expansion; uniform asymptotic expansion | phương pháp Laplace; khai triển pha dừng; khai triển tiệm cận đều |
| 6 | saddle point of a holomorphic function; path of steepest descent; method of steepest descent for integrals | điểm yên ngựa của hàm chỉnh hình; đường dốc nhất; phương pháp đường dốc nhất cho tích phân |
| 6 | simple saddle point; direction of steepest descent; cut plane | điểm yên ngựa đơn; hướng dốc nhất; mặt phẳng có vết cắt |
| 6 | group velocity; action (physics) | vận tốc nhóm; hàm tác dụng |
| 7 | hypergeometric function; generalized hypergeometric series; confluent hypergeometric function | hàm siêu bội; chuỗi siêu bội tổng quát; hàm siêu bội hợp lưu |
| 7 | contiguous relation; connection formula; quadratic transformation; Mellin-Barnes integral | hệ thức kề; công thức nối; phép biến đổi bậc hai; tích phân Mellin-Barnes |
| 8 | orthonormal polynomials of a measure; Christoffel-Darboux formula; Christoffel function | đa thức trực chuẩn của một độ đo; công thức Christoffel-Darboux; hàm Christoffel |
| 8 | Jacobi matrix; Gauss rule of a measure; Favard's theorem; moment problem | ma trận Jacobi ba đường chéo; quy tắc Gauss của một độ đo; định lý Favard; bài toán mômen |
| 8 | Jacobi polynomial; Gegenbauer polynomial; Laguerre polynomial; Mehler-Heine formula | đa thức Jacobi; đa thức Gegenbauer; đa thức Laguerre; công thức Mehler-Heine |
| 9 | Hankel function; modified Bessel function; spherical Bessel function | hàm Hankel; hàm Bessel biến dạng; hàm Bessel cầu |
| 9 | Fourier-Bessel series; McMahon expansion | chuỗi Fourier-Bessel; khai triển McMahon |
| 10 | abscissa of convergence of a Laplace transform; Lerch's theorem; Bromwich integral; Post-Widder formula | hoành độ hội tụ của biến đổi Laplace; định lý Lerch; tích phân Bromwich; công thức Post-Widder |
| 10 | completely monotone function; operational calculus; fractional integral | hàm đơn điệu hoàn toàn; phép tính toán tử; tích phân phân thứ |
| 10 | Abel's integral equation; Titchmarsh convolution theorem; Talbot's method | phương trình tích phân Abel; định lý tích chập Titchmarsh; phương pháp Talbot |
| 11 | Mellin transform; Mellin inversion theorem; fundamental strip | biến đổi Mellin; định lý nghịch đảo Mellin; dải cơ bản |
| 11 | harmonic sum; Ramanujan's master theorem; Hankel transform | tổng điều hòa (của biến đổi Mellin); định lý bậc thầy Ramanujan; biến đổi Hankel |
| 12 | Haar space; Kolmogorov criterion; alternation theorem for Haar spaces | không gian Haar; tiêu chuẩn Kolmogorov; định lý luân phiên cho không gian Haar |
| 12 | strong uniqueness; exchange method | tính duy nhất mạnh; phương pháp thay điểm |
| 12 | type of a rational function; Newman's theorem on rational approximation | kiểu của hàm hữu tỉ; định lý Newman về xấp xỉ hữu tỉ |
| 13 | Jackson's theorem; Favard's inequality; inverse theorem of approximation | định lý Jackson; bất đẳng thức Favard; định lý ngược của lý thuyết xấp xỉ |
| 13 | Bernstein's inequality for trigonometric polynomials; Markov brothers' inequality; interpolation formula of M. Riesz | bất đẳng thức Bernstein cho đa thức lượng giác; bất đẳng thức anh em Markov; công thức nội suy M. Riesz |
| 13 | second modulus of continuity; Zygmund class | môđun liên tục bậc hai; lớp Zygmund |
| 13 | saturation class; lethargy theorem; Bernstein constant | lớp bão hòa; định lý về sự hội tụ chậm tùy ý; hằng số Bernstein |

The registry has ma trận Jacobi for the matrix of partial derivatives. So the matrix of a recurrence is ma trận Jacobi ba đường chéo at its home, and ma trận Jacobi alone is a form of it only inside Chapter 8.

Volumes named in the front and back matter: N9 Phương trình đạo hàm riêng; N12 Lý thuyết phổ; N13 Giải tích điều hòa; N24 Phương trình tích phân; N25 Phương trình vi phân và sai phân trong miền phức; N39 Xấp xỉ hữu tỉ; T3 Lý thuyết số giải tích; C1 Giải tích số; D2 Tổ hợp; P3 Lý thuyết xác suất.

### 5.44 Integral equations (N24)

These words were decided from the plan (docs/plan/82_n24.md) and compared with the registry and with the Vietnamese pages of N3, N5, N7, N8, N9, N12, N13, C1, C3, C6 and P4. They hold for the whole volume. The words of those volumes stay. When a chapter makes a word a registry concept, the registry term rules.

These words have no firm source and wait for a native reader (#2560): tautochrone, single layer and double layer potential, jump relations, regularizer, finite part integral, partial indices, outer function, collectively compact, graded mesh, source condition, quadrature by expansion and finite section method. The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| kernel (of an integral equation); null space | nhân, as in N7 and N8; hạt nhân (the kernel of a linear map). Hạch stays in the fixed name hạch Mercer |
| equation of the first kind, of the second kind | phương trình loại một, loại hai, as in N7 |
| given function; unknown function; data | hàm cho trước; hàm ẩn; dữ kiện |
| resolvent kernel; resolvent of an operator | nhân giải; giải thức của toán tử, as in N7 and N12 |
| kernel with a weak singularity; singular kernel | nhân kỳ dị yếu; nhân kỳ dị |
| characteristic value; eigenvalue | giá trị đặc trưng, the reciprocal of an eigenvalue; trị riêng. Giá trị kỳ dị is a singular value |
| Fredholm alternative; solvable; condition for solvability | định lý luân phiên Fredholm; giải được; điều kiện giải được |
| determinant; minor; regularized determinant | định thức; định thức con; định thức chính quy hóa |
| Tikhonov's method, regularization; ill posed | chỉnh hóa Tikhonov, the registry form; đặt không chỉnh |
| regularizer (of an operator) | toán tử chính quy hóa (regularizer). It has no link with chỉnh hóa Tikhonov |
| rate (of decay); noise; noisy data | tốc độ (giảm); nhiễu; dữ kiện có nhiễu |
| renewal; life (of a lamp); replacement | đổi mới, as in P4; tuổi thọ; sự thay thế |
| line transform; support; tomography | biến đổi theo đường thẳng; giá; chụp cắt lớp |
| layer; density (on a curve); charge | lớp; mật độ; điện tích |
| potential | thế vị (of a density or a measure), as in thế vị Newton. Thế năng is an energy |
| jump (of a potential at a curve); jump relation | bước nhảy; hệ thức bước nhảy |
| inside, outside (of a closed curve); normal | phía trong, phía ngoài; pháp tuyến. The normal points out of the region: pháp tuyến hướng ra ngoài |
| Dirichlet problem, Neumann problem; outer problem | bài toán Dirichlet, bài toán Neumann; bài toán ngoài |
| capacity | dung lượng lôgarit in the full name, as dung lượng giải tích of N20. Dung tích is the Hausdorff content there, and the capacity of a box in S7. N9 has điện dung for the capacity of a set |
| corner (of a curve); arc; end of an arc | điểm gãy, as in N5; cung; đầu mút của cung |
| principal value; finite part | giá trị chính; phần hữu hạn |
| boundary value (of a function); boundary value problem | giá trị biên; bài toán biên |
| plate; wing; lift; crack; stress | tấm phẳng; cánh; lực nâng; vết nứt; ứng suất |
| symbol (of an operator) | ký hiệu, as in ký hiệu chính |
| index | chỉ số. The full name says of what: chỉ số của toán tử Fredholm, chỉ số của hệ số |
| winding number | số vòng quấn, the registry form |
| factorization; factor | phép phân tích thành nhân tử; nhân tử |
| half-line; half-plane; edge | nửa đường thẳng; nửa mặt phẳng; mép |
| Hankel operator, Hankel matrix; Toeplitz operator, Toeplitz matrix | toán tử Hankel, ma trận Hankel; toán tử Toeplitz, ma trận Toeplitz. The kind of object is always written |
| shift; compression to a half | toán tử dịch; phép thu hẹp lên một nửa |
| modulo compact operators; compact change | modulo các toán tử compact; thay đổi compact |
| nodes; weights; rule; step | nút; trọng số; công thức cầu phương, where N23 has quy tắc; bước |
| mesh; graded mesh | lưới; lưới phân bậc |
| condition number; iteration | số điều kiện; phép lặp |
| source, target (of a fast sum); near list, far list; tree of squares | điểm nguồn, điểm đích; danh sách gần, danh sách xa; cây các hình vuông |
| bound (noun); lower bound, upper bound; to bound | cận; cận dưới, cận trên; chặn. Bound is never giới hạn, and chặn is only the verb |
| stated without proof; conjecture; open | được phát biểu mà không chứng minh; giả thuyết; mở |
| potential (the function q in an equation of Sturm-Liouville type) | hàm thế. Thế vị is the potential of a density in Chapter 5 |
| max norm; trace ideal; midpoint rule | chuẩn max; iđêan vết; công thức trung điểm |
| mildly ill posed | đặt không chỉnh ở mức nhẹ |
| rate of failure, rate of an exponential law; rate of replacements | cường độ, as in P1; tốc độ thay thế |
| comparison test; argument principle; pairing | tiêu chuẩn so sánh; nguyên lý acgumen, as in N5; phép ghép cặp |
| slide (of Abel's problem); flux | máng trượt; thông lượng |
| normed ring; trace ideal; sine kernel | vành định chuẩn; iđêan vết; nhân sin |
| random walk; waveguide; photonic crystal; conductivity | bước đi ngẫu nhiên; ống dẫn sóng; tinh thể quang tử; độ dẫn điện |
| trapezoid rule; Gauss rule | công thức hình thang; công thức Gauss, as in C1 |
| pure tone; string | âm đơn; sợi dây |
| convergent sequence of rules; rectangle rule | dãy công thức cầu phương hội tụ; công thức hình chữ nhật |
| kernel that is cut off (at a bound) | nhân được cắt cụt |
| generalized eigenvector; unitarily similar | vectơ riêng suy rộng; đồng dạng unita |
| short name of Chapter 9 in the chapter graph (Half-line) | Nửa trục, only in that box; nửa đường thẳng in the text |
| ring, outermost ring; onion peeling | vành, vành ngoài cùng; bóc củ hành |
| interior problem; hole theorem (support theorem) | bài toán miền trong; định lý về lỗ (định lý về giá) |
| center of mass; phantom (test object); sharp bound | khối tâm; vật thử (phantom); cận chặt |
| outgoing solution; parallel curve; bounded rotation; cusp (of a curve) | nghiệm đi ra; đường song song; độ quay bị chặn; điểm lùi |
| peak (of a kernel); quasiconformal reflection; half axes (of an ellipse) | đỉnh nhọn; phép phản xạ tựa bảo giác; các bán trục |
| singular integral; gap (of a principal value), symmetric gap; extra term | tích phân kỳ dị; phần bỏ ra, phần bỏ ra đối xứng; số hạng thêm |
| dispersion relation; bilinear pairing; maximal Hilbert transform | hệ thức tán sắc; phép ghép cặp song tuyến; biến đổi Hilbert cực đại |
| left and right side of a curve (limits from the left and from the right) | bên trái và bên phải đường cong; giới hạn từ bên trái, từ bên phải |
| trapezoidal rule | công thức hình thang, as in "công thức cầu phương" |
| upper left corner (of a matrix); the two neighboring diagonals; pivot | góc trên bên trái; hai đường chéo bên cạnh; phần tử trụ |
| essential range (of a symbol); geometric mean; inner function; second difference | miền giá trị cốt yếu; trung bình nhân; hàm trong; sai phân cấp hai |
| spontaneous magnetization (of the Ising model) | độ từ hóa tự phát |
| wing flap; circulation; streamline; density (of a fluid) | cánh tà; lưu số; đường dòng; khối lượng riêng |
| commutator; quasi-inverse; truncated integral | hoán tử; tựa nghịch đảo; tích phân cắt cụt |
| crack (in a solid), crack opening; thin screen | vết nứt, độ mở của vết nứt; màn chắn mỏng |
| almost bounded; class (of an end of an arc); matrix function | gần như bị chặn; lớp (tại đầu mút); hàm ma trận |
| oblique derivative problem; operator of Schwarz; Hardy projection | bài toán đạo hàm theo phương xiên; toán tử Schwarz; phép chiếu Hardy |
| flux; gray atmosphere; half-line; winding number | thông lượng; khí quyển xám; nửa đường thẳng; số vòng quấn |
| inverse up to compact operators; null vector; Weyl spectrum | nghịch đảo modulo các toán tử compact; vectơ của hạt nhân; phổ Weyl |
| plain sum; 5h rule; translation of an expansion; low numerical rank | tổng thường; quy tắc 5h; phép dời tâm; hạng thấp về mặt số trị |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | resolvent kernel; iterated kernel; Volterra kernel with a weak singularity | nhân giải; nhân lặp; nhân Volterra kỳ dị yếu |
| 1 | Mittag-Leffler function; comparison principle for Volterra equations; Volterra equation of the first kind | hàm Mittag-Leffler; nguyên lý so sánh cho phương trình Volterra; phương trình Volterra loại một |
| 1 | Paley-Wiener theorem for Volterra equations; renewal density | định lý Paley-Wiener về phương trình Volterra; mật độ đổi mới |
| 2 | degenerate kernel; kernel with a weak singularity; transposed kernel | nhân suy biến; nhân kỳ dị yếu; nhân chuyển vị |
| 2 | characteristic value of a kernel; Hadamard's inequality for determinants | giá trị đặc trưng của một nhân; bất đẳng thức Hadamard cho định thức |
| 2 | Fredholm determinant; Fredholm's first minor; regularized determinant | định thức Fredholm; định thức con thứ nhất của Fredholm; định thức chính quy hóa |
| 2 | determinant of the identity plus a trace class operator | định thức của toán tử đồng nhất cộng một toán tử lớp vết |
| 3 | singular value expansion of a kernel; best degenerate approximation; approximation number (of an operator) | khai triển của một nhân theo giá trị kỳ dị; xấp xỉ suy biến tốt nhất; số xấp xỉ (của một toán tử) |
| 3 | Weyl's multiplicative inequality (between eigenvalues and singular values); integral equation of the first kind | bất đẳng thức Weyl dạng tích (giữa trị riêng và giá trị kỳ dị); phương trình tích phân loại một |
| 3 | Picard's criterion; source condition; Jentzsch's theorem | tiêu chuẩn Picard; điều kiện nguồn; định lý Jentzsch |
| 4 | Abel's equation with a general kernel; tautochrone; line transform of a radial function | phương trình Abel với nhân tổng quát; đường đẳng thời; biến đổi theo đường thẳng của hàm xuyên tâm |
| 4 | Radon's inversion formula; Cormack's formula | công thức nghịch đảo Radon; công thức Cormack |
| 4 | support theorem for the Radon transform; moment conditions for the Radon transform | định lý về giá cho biến đổi Radon; điều kiện mômen cho biến đổi Radon |
| 5 | double layer potential; single layer potential; jump relations | thế vị lớp kép; thế vị lớp đơn; các hệ thức bước nhảy |
| 5 | boundary integral equation; equilibrium density; logarithmic capacity | phương trình tích phân biên; mật độ cân bằng; dung lượng lôgarit |
| 5 | Neumann-Poincaré operator; Plemelj's symmetrization | toán tử Neumann-Poincaré; phép đối xứng hóa Plemelj |
| 6 | Cauchy integral of a density; Sokhotski-Plemelj formulas; singular Cauchy operator | tích phân Cauchy của một mật độ; các công thức Sokhotski-Plemelj; toán tử Cauchy kỳ dị |
| 6 | Privalov's theorem; Poincaré-Bertrand formula; Hilbert kernel | định lý Privalov; công thức Poincaré-Bertrand; nhân Hilbert |
| 7 | singular integral equation; regularizer of an operator; transposed singular equation | phương trình tích phân kỳ dị; toán tử chính quy hóa của một toán tử; phương trình kỳ dị chuyển vị |
| 7 | finite Hilbert transform; airfoil equation; Symm's equation | biến đổi Hilbert hữu hạn; phương trình cánh máy bay; phương trình Symm |
| 7 | finite part integral; hypersingular integral equation | tích phân phần hữu hạn; phương trình tích phân siêu kỳ dị |
| 8 | Riemann-Hilbert problem; index of the coefficient of a Riemann-Hilbert problem; canonical solution of a Riemann-Hilbert problem | bài toán Riemann-Hilbert; chỉ số của hệ số trong bài toán Riemann-Hilbert; nghiệm chính tắc của bài toán Riemann-Hilbert |
| 8 | Hilbert's boundary value problem; partial indices; Birkhoff factorization | bài toán biên Hilbert; các chỉ số riêng; phân tích Birkhoff |
| 9 | Wiener-Hopf operator; symbol of a Wiener-Hopf operator; Wiener-Hopf factorization | toán tử Wiener-Hopf; ký hiệu của toán tử Wiener-Hopf; phân tích Wiener-Hopf |
| 9 | Krein's theorem on the half-line; Wiener-Hopf technique; Milne problem | định lý Krein trên nửa đường thẳng; kỹ thuật Wiener-Hopf; bài toán Milne |
| 9 | Hopf's constant; finite section method | hằng số Hopf; phương pháp cắt hữu hạn |
| 10 | Hardy space of the circle; outer function; Toeplitz operator; symbol of a Toeplitz operator | không gian Hardy của đường tròn; hàm ngoài; toán tử Toeplitz; ký hiệu của toán tử Toeplitz |
| 10 | Hankel operator; Toeplitz determinant; Nehari's theorem | toán tử Hankel; định thức Toeplitz; định lý Nehari |
| 10 | first limit theorem of Szegő; strong limit theorem of Szegő; Fisher-Hartwig symbol | định lý giới hạn thứ nhất của Szegő; định lý giới hạn mạnh của Szegő; ký hiệu Fisher-Hartwig |
| 11 | Atkinson's theorem; Calkin algebra; Toeplitz algebra; Gohberg-Krein index theorem | định lý Atkinson; đại số Calkin; đại số Toeplitz; định lý chỉ số Gohberg-Krein |
| 11 | Coburn's lemma; trace formula for the index; Noether's index theorem; matrix symbol | bổ đề Coburn; công thức vết cho chỉ số; định lý chỉ số Noether; ký hiệu ma trận |
| 12 | Nyström method; collectively compact; product integration; quadrature for a logarithmic kernel | phương pháp Nyström; compact chung; cầu phương theo tích; cầu phương cho nhân lôgarit |
| 12 | graded mesh; quadrature by expansion; projection method | lưới phân bậc; cầu phương bằng khai triển; phương pháp chiếu |
| 12 | multipole expansion; local expansion; fast multipole method | khai triển đa cực; khai triển địa phương; phương pháp đa cực nhanh |

Volumes named in the front and back matter: N9 Phương trình đạo hàm riêng; N11 Phương trình eliptic; N12 Lý thuyết phổ; N13 Giải tích điều hòa; N23 Hàm đặc biệt, tiệm cận và xấp xỉ; N25 Phương trình vi phân và sai phân trong miền phức; N28 Lý thuyết chỉ số; N38 Phương trình Painlevé và bài toán Riemann-Hilbert; N40 Bài toán ngược; N52 Độ đo điều hòa và tính khả trường; P3 Lý thuyết xác suất; P4 Quá trình ngẫu nhiên; P9 Ma trận ngẫu nhiên; C1 Giải tích số; C3 Đại số tuyến tính số; C6 Xử lý tín hiệu; C26 Đại số tuyến tính số ngẫu nhiên hóa; C42 Sóng điện từ và quang tử.

### 5.45 Symplectic geometry (G16)

These words were decided from the plan (docs/plan/83_g16.md) and compared with the registry and with the Vietnamese pages of A2, G2, G4, G5, G8, G9, C4 and C8. They hold for the whole volume. The words of those volumes stay. When a chapter makes a word a registry concept, the registry term rules.

These words have no firm source and wait for a native reader (#2560): coisotropic, tamed (complex structure), symplectic cut, symplectic folding, flux, overtwisted disk, front projection, symplectization, bubbling, neck, displacement energy, Gromov width, staircase, linking argument and non-squeezing. The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| symplectic (form, manifold, map, basis) | symplectic, never ngẫu đối: dạng symplectic, đa tạp symplectic, ánh xạ symplectic, cơ sở symplectic |
| canonical one-form; canonical transformation | 1-dạng chính tắc; phép biến đổi chính tắc, as in C8 |
| Lagrangian (subspace, submanifold) | không gian con Lagrange, đa tạp con Lagrange. "Lagrangian" without a noun is the function $L$ of C8, so a sentence of G16 always has the noun |
| isotropic; coisotropic | đẳng hướng, as in A2; đối đẳng hướng. The isotropic Riemannian manifold of G8 is another property, and the text says so once |
| symplectic complement | phần bù symplectic. It can meet the subspace, so it is no phần bù trực tiếp |
| width; capacity | bề rộng; dung lượng. Dung lượng is also the word of D5, P5 and N13, and S7 has dung tích, so the first use has the adjective symplectic |
| compatible; tamed | tương thích; bị thuần hóa (tamed) |
| moment map; momentum map | ánh xạ mômen; ánh xạ động lượng, as Section 5.14 says |
| action (of a group); action (of a path, of a loop) | tác động; tác dụng, as in C8 |
| action functional | phiếm hàm tác dụng |
| orbit; orbit map; stabilizer | quỹ đạo; ánh xạ quỹ đạo; nhóm con ổn định, as in A3 and G4 |
| free action; proper action; quotient | tác động tự do; tác động riêng; thương |
| reduction (of a space by a symmetry) | phép rút gọn symplectic. Phép quy dẫn is the reduction of one problem to another |
| reduced space | không gian rút gọn |
| blow-up (symplectic); blow-up (of a solution) | phép nổ, as in G7; bùng nổ, as in N9 |
| cut (symplectic); cut-off function | phép cắt symplectic; hàm cắt |
| polytope; facet; edge; vertex | đa diện lồi, as in C4; mặt tối đa, as in C7; cạnh; đỉnh |
| weight (of a torus action); lattice | trọng, as in A9; dàn. Trọng số is the weight of an edge or of a sum |
| flow; isotopy; path of maps | dòng; phép đẳng luân; đường các ánh xạ |
| Hamiltonian; Hamiltonian vector field; Hamiltonian flow | hàm Hamilton; trường vectơ Hamilton; dòng Hamilton |
| flux | thông lượng, as in N2 |
| energy level; hypersurface; characteristic; leaf | mức năng lượng; siêu mặt; đường đặc trưng; lá |
| closed orbit; closed characteristic; period | quỹ đạo đóng; đường đặc trưng đóng; chu kỳ |
| contact structure; contact form; contact planes | cấu trúc tiếp xúc; dạng tiếp xúc; các mặt phẳng của cấu trúc tiếp xúc, as in G4. Mặt phẳng tiếp xúc stays the tangent plane |
| tight; overtwisted | chặt; xoắn quá mức (overtwisted) |
| front (of a Legendrian knot); cusp; crossing | hình chiếu front; điểm lùi; điểm bắt chéo |
| knot; writhe; unknot | nút; số vặn; nút tầm thường |
| holomorphic curve; bubble; neck | đường cong chỉnh hình; bong bóng; cổ |
| energy (of a map); energy (of a mechanical system) | năng lượng, for both, as in G5 and C8 |
| ball; sphere; disk; cylinder; shadow | hình cầu, as in N2 and N5; mặt cầu; đĩa, as in the registry; hình trụ; hình chiếu |
| to squeeze; squeezing; non-squeezing | nén; phép nén; không nén được, as in C8 |
| packing; full packing; volume bound | phép xếp; phép xếp đầy; cận theo thể tích |
| rigidity; flexibility; $h$-principle | tính cứng; tính mềm dẻo; nguyên lý $h$, as in G9 |
| to displace; displaceable; displacement energy | dời khỏi chính nó; dời được; năng lượng dời |
| generating function | hàm sinh, as in C8. It has no link with the hàm sinh of D2, and the text says so once |
| fixed point; nondegenerate | điểm bất động; không suy biến |
| winding number; loop; closed curve | số vòng quấn; vòng, and vòng lặp in G4 Chapter 12; đường cong đóng |
| stated without proof | được phát biểu mà không chứng minh |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | symplectic complement; isotropic subspace of a symplectic space | phần bù symplectic; không gian con đẳng hướng của không gian symplectic |
| 1 | coisotropic subspace; Lagrangian subspace; symplectic group | không gian con đối đẳng hướng; không gian con Lagrange; nhóm symplectic |
| 1 | compatible complex structure; tamed complex structure | cấu trúc phức tương thích; cấu trúc phức bị thuần hóa |
| 1 | Lagrangian Grassmannian; Maslov index | đa tạp Grassmann Lagrange; chỉ số Maslov |
| 1 | Williamson normal form; linear symplectic width | dạng chuẩn Williamson; bề rộng symplectic tuyến tính |
| 2 | symplectomorphism; Moser's method | vi phôi symplectic; phương pháp Moser |
| 2 | Darboux theorem; Darboux chart | định lý Darboux; bản đồ Darboux |
| 2 | Kodaira-Thurston manifold; symplectic submanifold; Fubini-Study form | đa tạp Kodaira-Thurston; đa tạp con symplectic; dạng Fubini-Study |
| 3 | symplectic vector field; flux homomorphism | trường vectơ symplectic; đồng cấu thông lượng |
| 3 | Hamiltonian diffeomorphism; group of Hamiltonian diffeomorphisms | vi phôi Hamilton; nhóm các vi phôi Hamilton |
| 3 | characteristic foliation of a hypersurface | phân lá đặc trưng của siêu mặt |
| 3 | Poisson manifold; Lie-Poisson bracket | đa tạp Poisson; móc Lie-Poisson |
| 4 | Lagrangian submanifold; isotropic submanifold; coisotropic submanifold | đa tạp con Lagrange; đa tạp con đẳng hướng; đa tạp con đối đẳng hướng |
| 4 | conormal bundle; Weinstein neighborhood theorem | phân thớ đối pháp; định lý lân cận Weinstein |
| 4 | exact Lagrangian submanifold; Whitney sphere | đa tạp con Lagrange khớp; mặt cầu Whitney |
| 4 | Maslov class; Lagrangian product torus | lớp Maslov; xuyến tích Lagrange |
| 5 | moment map; symplectic action; Hamiltonian group action | ánh xạ mômen; tác động symplectic; tác động Hamilton của nhóm |
| 5 | coadjoint orbit; Kirillov-Kostant-Souriau form | quỹ đạo đối phụ hợp; dạng Kirillov-Kostant-Souriau |
| 6 | symplectic reduction; reduced space; polygon space | phép rút gọn symplectic; không gian rút gọn; không gian các đa giác |
| 6 | symplectic cut; symplectic blow-up; Duistermaat-Heckman theorem | phép cắt symplectic; phép nổ symplectic; định lý Duistermaat-Heckman |
| 7 | symplectic toric manifold; Delzant polytope; moment polytope | đa tạp symplectic toric; đa diện Delzant; đa diện mômen |
| 7 | Atiyah-Guillemin-Sternberg convexity theorem; Schur-Horn theorem | định lý lồi Atiyah-Guillemin-Sternberg; định lý Schur-Horn |
| 7 | Hirzebruch trapezoid | hình thang Hirzebruch |
| 8 | Reeb vector field; Liouville vector field; symplectization | trường vectơ Reeb; trường vectơ Liouville; phép symplectic hóa |
| 8 | hypersurface of contact type; contactomorphism | siêu mặt kiểu tiếp xúc; vi phôi tiếp xúc |
| 8 | Legendrian submanifold; front projection | đa tạp con Legendre; phép chiếu front |
| 8 | Thurston-Bennequin number; overtwisted disk; Weinstein conjecture | số Thurston-Bennequin; đĩa xoắn quá mức; giả thuyết Weinstein |
| 9 | almost complex structure; Nijenhuis tensor; Kähler manifold | cấu trúc hầu phức; tensor Nijenhuis; đa tạp Kähler |
| 9 | pseudoholomorphic curve; bubbling | đường cong giả chỉnh hình; hiện tượng tạo bong bóng |
| 9 | Gromov compactness theorem for holomorphic curves | định lý compact Gromov cho đường cong chỉnh hình |
| 10 | non-squeezing theorem; symplectic embedding | định lý không nén được; phép nhúng symplectic |
| 10 | symplectic ball packing; linking argument | phép xếp hình cầu symplectic; lập luận móc nối |
| 11 | symplectic capacity; Gromov width; Hofer-Zehnder capacity | dung lượng symplectic; bề rộng Gromov; dung lượng Hofer-Zehnder |
| 11 | symplectic homeomorphism; Hofer norm; Hofer metric | phép đồng phôi symplectic; chuẩn Hofer; mêtric Hofer |
| 11 | displacement energy; symplectic folding; symplectic staircase | năng lượng dời; phép gấp symplectic; cầu thang symplectic |
| 12 | Arnold conjecture; generating function quadratic at infinity | giả thuyết Arnold; hàm sinh toàn phương ở vô cực |
| 12 | cup length; nondegenerate fixed point; discrete Hamiltonian path | độ dài cup; điểm bất động không suy biến; đường Hamilton rời rạc, which has no link with the đường đi Hamilton of D3 |

Words that the chapters added:

| Chapter | English | Vietnamese |
|---|---|---|
| 1, 2 | affine (chart, symplectic map) | bản đồ afin; ánh xạ symplectic afin |
| 2 | mapping torus; foot point (of a covector); handle | xuyến ánh xạ; điểm gốc; quai |
| 2 | symplectomorphic to; continued by 0 | vi phôi symplectic với; được mở rộng bằng 0 |
| 2 | total area; total volume | tổng diện tích; tổng thể tích |
| 3 | Casimir function; bivector; symplectic leaf | hàm Casimir; song vectơ; lá symplectic |
| 3 | Weinstein's splitting theorem; flux conjecture; Alexander trick | định lý tách Weinstein; giả thuyết thông lượng; thủ thuật Alexander |
| 3 | regular level; swept area; last map (of a flow); proper map | mức chính quy; diện tích quét được; ánh xạ cuối; ánh xạ riêng |
| 3 | Dehn twist; implicit midpoint rule; ring | phép xoắn Dehn; công thức trung điểm ẩn; hình vành khăn |
| 4 | push-off; self-intersection number; antidiagonal | phép đẩy lệch; số tự giao; phản đường chéo |
| 4 | lobe (of a figure eight); sector; immersed curve | thùy; hình quạt; đường cong dìm |
| 4 | section (of a surface by a plane); section (of a bundle) | mặt cắt; lát cắt |
| 4 | area class; rotation number; slogan | lớp diện tích; chỉ số quay; khẩu hiệu |
| 4 | nearby Lagrangian conjecture | giả thuyết về các đa tạp con Lagrange ở gần |
| 5 | effective action; error (of a moment map); cocycle | tác động trung thành; sai lệch; đối chu trình |
| 5 | sheet (of a covering); sheet (of a hyperboloid) | lá; tầng |
| 5 | motion (of the plane); scaling; Heisenberg group | phép dời hình; phép co giãn; nhóm Heisenberg |
| 5 | zone (of a sphere); band; orthant; half-cone | đới cầu; dải; góc tọa độ; nửa mặt nón |
| 5 | homogeneous Hamiltonian space; points over an edge | không gian Hamilton thuần nhất; các điểm nằm phía trên một cạnh |
| 5 | spectrum; flag; quantization | phổ; cờ; lượng tử hóa |
| 6 | slice (of an action); basic form; central value | lát; dạng cơ sở; giá trị trung tâm |
| 6 | shifting trick; reduction in stages; normal form near a level | thủ thuật dịch chuyển; rút gọn theo giai đoạn; dạng chuẩn ở gần một mức |
| 6 | bending flow; flat triangle | dòng uốn; tam giác dẹt |
| 6 | connection form; magnetic term; density | dạng liên thông; số hạng từ; mật độ |
| 6 | cone point; shell; to blow up a point | đỉnh nón; lớp vỏ; nổ một điểm |
| 7 | inward normal; corner chart; corner ball | pháp tuyến trong; bản đồ tại đỉnh; hình cầu tại đỉnh |
| 7 | side (of a polytope); to cut a corner; lattice length | mặt bên, and cạnh in the plane; cắt một góc; độ dài theo dàn |
| 7 | automorphism; doubly stochastic; dent | tự đẳng cấu; ngẫu nhiên kép; chỗ lõm |
| 7 | toric variety; fan; sector (between two rays) | đa tạp đại số toric; quạt; miền góc, since hình quạt is a bounded sector |
| 7 | Hirzebruch surface | mặt Hirzebruch |
| 8 | skate; blade | giày trượt; lưỡi giày |
| 8 | coorientable; circle bundle; plane field | đối định hướng được; phân thớ đường tròn; trường mặt phẳng |
| 8 | strand (of a knot); branch (of a front); zigzag | sợi; nhánh; đoạn răng cưa |
| 8 | loose (Legendrian knot); flexible; rigid | lỏng; mềm dẻo; cứng |
| 8 | contact Hamiltonian; helix; heuristic argument | hàm Hamilton tiếp xúc; đường xoắn ốc; lập luận kinh nghiệm |
| 9 | $J$-sphere; competitor (of a minimal surface); generic | $J$-mặt cầu; ánh xạ so sánh; điển hình, since tổng quát is "general" |
| 9 | regular structure; expected dimension; evaluation map | cấu trúc chính quy; số chiều kỳ vọng; ánh xạ lấy giá trị |
| 9 | monotonicity; positivity of intersections; least area | tính đơn điệu; tính dương của các giao điểm; diện tích nhỏ nhất |
| 9 | symplectic area; antilinear; vector product | diện tích symplectic; tuyến tính liên hợp; tích có hướng |
| 10 | linked with; half ball; approximate orbit | móc nối với; nửa hình cầu; quỹ đạo xấp xỉ |
| 10 | resonance; gradient flow; mountain pass theorem | cộng hưởng; dòng gradient; định lý qua núi |
| 10 | symplectic camel; uncertainty relation | con lạc đà symplectic; hệ thức bất định |
| 10 | fraction (of a packing); full packing; spherical cap | tỉ lệ; phép xếp đầy; chỏm cầu |
| 11 | polydisc; cylindrical capacity; extreme capacities | đa đĩa; dung lượng trụ; các dung lượng cực biên |
| 11 | conformal (axiom of a capacity); admissible function | bảo giác, the name of the axiom and not a claim on angles; hàm chấp nhận được |
| 11 | oscillation; plateau; dense set of levels | dao độ; phần phẳng; tập trù mật các mức |
| 11 | to displace a set (move it off itself); suspension; wrap | dời một tập khỏi chính nó; phép treo; phép cuốn |
| 11 | polar body; support function; billiard path | vật đối cực; hàm tựa; đường bi-a |
| 11 | Lagrangian product; Fibonacci staircase; preprint | tích Lagrange; cầu thang Fibonacci; bản thảo |
| 12 | small map; discrete action; broken path | ánh xạ nhỏ; tác dụng rời rạc; đường gãy |
| 12 | displacement; contractible fixed point; relative cup product | độ dịch chuyển; điểm bất động co rút được; tích cup tương đối |
| 12 | Morse function; index of a field; standard map | hàm Morse; chỉ số của trường; ánh xạ chuẩn |
| 12 | torsion; refereed; claim; integer shift | phần xoắn; bình duyệt; tuyên bố; phép dịch nguyên |

Volumes named in the front and back matter: G36 Lý thuyết Floer; C43 Cơ học thiên thể; X5 Đối xứng gương; G15 Hình học phức; G39 Hình học nhiệt đới; G21 Lý thuyết gauge; G12 Nhóm Lie; G18 Tôpô số chiều thấp; G26 Hình học lồi; G42 Hình học lồi tiệm cận; C14 Cơ học lượng tử; N16 Lý thuyết ergodic.

### 5.46 Combinatorial optimization (C7)

These words were decided from the plan (docs/plan/84_c7.md) and compared with the registry and with the Vietnamese pages of C4, D1, D3, D12, D14 and P5. They hold for the whole volume. The words of C4, D1, D3, D12, A1 and P1 stay. When a chapter makes a word a registry concept, the registry term rules. The title of the volume is Tối ưu tổ hợp, as the where-next pages of C4, D3, D12 and D14 have it.

These words have no firm source and wait for a native reader (#2560): preflow, excess and active vertex (of a flow), order of largest adjacency, submodular, unimodular (of a matrix), moat, contraction of a set of vertices, blossom inequality, uncrossing, laminar, T-join, polymatroid, circuit of a matroid, extended formulation, slack matrix, nonnegative rank, isolation lemma, dual fitting, integrality gap, slack (of a pair or an edge), one-tree, interval matrix, first closure and lifting (of an inequality), exchange graph, coloop, co-independent, transversal matroid, weight splitting, arboricity, matroid parity problem, supermodular, modular (function), monotone (function on sets), minimum norm point, discrete separation theorem, half-integral, makespan, iterative rounding, witness (of a client). The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| linear program; integer linear program; semidefinite program | bài toán quy hoạch tuyến tính; bài toán quy hoạch nguyên; bài toán quy hoạch nửa xác định. LP stays in tables and figures |
| primal; dual (program, solution, variable) | gốc; đối ngẫu: bài toán gốc, nghiệm đối ngẫu, biến đối ngẫu |
| polytope; polyhedron | đa diện lồi; tập đa diện, as in C4. In a compound name đa diện is enough: đa diện cặp ghép, đa diện cây khung |
| corner; extreme point; vertex (of a graph) | góc, in everyday text; điểm cực biên, as in C4; đỉnh. Đỉnh is not used for a corner in a sentence that also has a graph |
| face; facet | mặt; mặt tối đa. Mặt of a plane graph (D3) occurs only in one exercise of Chapter 5 |
| whole, integral (solution, point); fractional | nguyên; phân số: nghiệm nguyên, nghiệm phân số |
| relaxation (of a problem) | bài toán nới lỏng, as in D14. Phép nới lỏng is the relaxation of an edge in D12 |
| rounding; randomized rounding | phép làm tròn; phép làm tròn ngẫu nhiên hóa. Làm tròn ngẫu nhiên is the stochastic rounding of floating-point numbers in C1 |
| certificate; bound; ratio; gap | chứng chỉ; cận; tỉ số; khe. Khe nguyên is the integrality gap |
| tight (inequality, set) | chặt |
| cost; weight; price; length | chi phí; trọng số; giá; độ dài |
| capacity (of an arc) | khả năng thông qua, as in D12. Dung lượng is the capacity of a channel in P5 |
| cut; minimum cut; cut (as an added inequality) | lát cắt; lát cắt cực tiểu; nhát cắt, and mặt phẳng cắt for a cutting plane |
| arc; edge; digraph | cung; cạnh; đồ thị có hướng |
| tour; walk; trail; closed walk | lộ trình, as in D12 and C4; hành trình, đường đi không lặp cạnh and hành trình khép kín, as in D1 and D3 |
| arborescence | cây có hướng từ gốc. The registry concept of D3 is cây có hướng về gốc, whose arcs go to the root; in C7 the arcs leave the root, and the text says so at the first use |
| blossom; to shrink; to expand; pseudonode | bông hoa, as in D3; co lại; mở ra; đỉnh giả |
| moat; circle (around a town) | hào; hình tròn |
| laminar family; to uncross | họ lồng nhau; gỡ chồng chéo |
| submodular; supermodular; modular (set function) | dưới môđun, as in P5; trên môđun; môđun. The log-siêu môđula functions of D4 keep their name |
| unimodular; totally unimodular; total unimodularity | unimodular; unimodular hoàn toàn; tính unimodular hoàn toàn, as in D3 and D12 |
| matroid; independent; base; rank; circuit; loop | matroid; độc lập; cơ sở; hạng; mạch; phần tử khuyên. Chu trình stays for a cycle of a graph |
| deletion; contraction (of a matroid) | phép xóa; phép co |
| separation; separation oracle | bài toán tách; thủ tục tách. Lời sấm is the oracle of D14 and is not used here |
| oracle (in general) | thủ tục cho sẵn, with the English word in brackets |
| value oracle; independence oracle | thủ tục cho giá trị; thủ tục kiểm tra tính độc lập |
| facility; client; to open (a facility) | cơ sở phục vụ; khách hàng; mở. Cơ sở alone is a base |
| terminal (of a Steiner tree); Steiner vertex | đỉnh bắt buộc; đỉnh Steiner |
| travelling salesman problem; subtour | bài toán người du lịch; lộ trình con |
| approximation algorithm; ratio; hardness of approximation | thuật toán xấp xỉ; tỉ số; độ khó của việc xấp xỉ |
| postman; assignment; doubling | người đưa thư; phép phân công; nhân đôi |

Words from the pages of Chapters 1 and 2, for the later chapters:

| English | Vietnamese |
|---|---|
| route; network of roads; pairing; to split (into groups) | đường đi; mạng đường; cách ghép cặp; chia nhóm |
| instance; ground set; routine; complete search | thể hiện; tập nền; thủ tục; tìm kiếm vét cạn |
| multiplier (of a row); pivot step; pivot (element); nonbasic unknown | hệ số nhân; phép đổi cơ sở; phần tử trụ; ẩn không cơ sở |
| strict; free (unknown); superfluous (row); dual feasible | nghiêm ngặt; tự do; thừa; chấp nhận được đối ngẫu |
| main form (of duality); complementary slackness | dạng chính; điều kiện bù, as in C4 |
| minimal face; proper face; full dimension | mặt cực tiểu; mặt thực sự; số chiều đầy đủ |
| violated inequality; cutting loop; exchange argument | bất đẳng thức bị vi phạm; vòng lặp cắt; lập luận trao đổi |
| nested sets (a chain) | dãy tập lồng nhau. Họ lồng nhau is a laminar family |
| TDI | TDI stays, as the short form of nguyên đối ngẫu hoàn toàn |
| unit ball; unit disk; half axis; affine map | quả cầu đơn vị; hình tròn đơn vị; bán trục; ánh xạ afin |
| exposed point; convex body | điểm lộ, with the English word in brackets; vật thể lồi |
| subdeterminant; elimination | định thức con; phép khử |
| largest flow, smallest cut | luồng lớn nhất, lát cắt nhỏ nhất, in everyday text. Cực đại and cực tiểu stay in the names of the problems |
| preprint; refereed; claim | bản thảo; đã qua bình duyệt; tuyên bố |
| weight; limit (of a knapsack) | trọng lượng, as in D12; giới hạn. Trọng số is the weight of an edge or of an element |

Words from the pages of Chapter 3, for the later chapters:

| English | Vietnamese |
|---|---|
| string; knot; pin; net (of strings) | sợi dây; nút; đinh ghim; tấm lưới |
| tight, slack (string) | căng, chùng. A tight arc is cung chặt |
| potential; reduced cost | thế; chi phí rút gọn |
| to telescope | tổng thu gọn lại |
| guess; guided search; allowed (guess) | ước đoán; tìm kiếm có ước đoán; được phép |
| to finish (a vertex); open vertex; rule for ties | hoàn tất; đỉnh đang mở; quy tắc khi bằng nhau |
| reachable from; layers (by distance) | tới được từ; các tầng |
| tail, head (of an arc); loop; parallel arcs | đuôi, đầu, as in D3 and D12; khuyên; cung song song |
| $s$-$t$ cut; packing of cuts; to fit into | lát cắt $s$-$t$; phép xếp các lát cắt; xếp vừa vào |
| mean (of a cycle) | trung bình |
| partition; class; component | phân hoạch; lớp; thành phần |
| block; cut vertex | khối; đỉnh cắt |
| contraction (of a set of vertices); to contract; to expand | phép co, with the English word in brackets; co; mở ra |
| branching; disjoint arborescences | rừng có hướng từ gốc, with the English word in brackets; các cây có hướng từ gốc rời nhau |
| critical set; weakest set | tập tới hạn; tập yếu nhất |
| star (a tree); ring road | hình sao; đường vành đai |
| checker; round (of an algorithm) | bộ kiểm tra; vòng |

Words from the pages of Chapter 4, for the later chapters:

| English | Vietnamese |
|---|---|
| source; sink; room; residual network | đỉnh phát; đỉnh thu; phần còn trống, or chỗ trống in everyday text; mạng thặng dư, as in D12 |
| full, empty (arc); flow arc | đầy, rỗng; cung có luồng |
| excess; preflow; active vertex | lượng dư; tiền luồng; đỉnh hoạt động, each with the English word in brackets at the first use |
| height function; push; relabel; saturating push | hàm độ cao; phép đẩy; phép gán nhãn lại; phép đẩy làm đầy |
| gap (of heights); highest vertex; first in, first out | khoảng trống, because khe is the gap between two values; đỉnh cao nhất; vào trước, ra trước |
| fractional cut; amount | lát cắt phân số; lượng |
| forward arc, reverse arc | cung thuận, cung ngược |
| supply; demand; circulation; feasible flow | lượng cung cấp, because cung alone is an arc; nhu cầu; lưu thông; luồng chấp nhận được |
| to send around a cycle; to cancel a cycle | gửi đi một vòng theo chu trình; triệt tiêu một chu trình |
| successive shortest paths; minimum mean canceling | các đường đi ngắn nhất liên tiếp; triệt tiêu theo trung bình nhỏ nhất |
| assignment problem; worker; job | bài toán phân công; người thợ; việc |
| to cross (two sets); to divide (a branch); to separate | chồng chéo nhau; chia cắt; tách |
| order of largest adjacency; noted cut; critical | thứ tự kề lớn nhất, with the English word in brackets; lát cắt được ghi lại; tới hạn |
| contraction at random; to destroy, to survive (a cut) | phép co ngẫu nhiên; phá hỏng, sống sót |
| goods (two kinds in one network); pass (of a queue) | loại hàng; lượt |
| grid; random network; with high probability | lưới; mạng ngẫu nhiên; với xác suất cao |
| sparsest cut; expander | lát cắt thưa nhất; đồ thị giãn nở |

Words from the pages of Chapter 5, for the later chapters:

| English | Vietnamese |
|---|---|
| partner; free (vertex, person, job) | bạn cặp, as in D3; tự do. Always free is luôn tự do |
| slack (of a pair or an edge) | độ hở, with the English word in brackets at the first use. Biến bù is the slack variable of a row, and chùng a slack string |
| radius (of a circle); width (of a moat); to cross a moat | bán kính; bề rộng; vượt qua hào |
| outer, inner (vertex, node) | ngoài, trong, for the even and the odd vertices of D3 |
| outermost (node); away (in no tree) | ngoài cùng; vắng, because ngoài is taken |
| base (of a blossom); parent; child; bridge | đế, as in D3; cha; con; cây cầu |
| to grow; to shrink; to augment; to expand (the four events) | phát triển; co lại; tăng; mở ra |
| phase; round; event | pha, as in D12; vòng; sự kiện |
| person; job; agency | người, because người thợ of Chapter 4 is a worker; việc; công ty môi giới |
| matching program; subject to | bài toán quy hoạch cặp ghép; với điều kiện |
| odd cut; odd set; half-integral | lát cắt lẻ; tập lẻ; nửa nguyên |
| matching of the largest weight; cheapest perfect matching | cặp ghép có trọng số lớn nhất; cặp ghép hoàn hảo rẻ nhất, in everyday text for the one of minimum cost |
| edge cover; saving; to double (an edge) | phủ cạnh; khoản tiết kiệm; nhân đôi |
| $T$-join; to join in pairs; symmetric difference | $T$-nối, with the English word in brackets at the first use; nối thành từng cặp; hiệu đối xứng |
| street; crossing (of streets); one-way street | con phố; giao lộ; phố một chiều |
| the easy half (of a theorem) | nửa dễ |

Words from the pages of Chapter 6, for the later chapters:

| English | Vietnamese |
|---|---|
| perfect matching polytope; matching polytope | đa diện cặp ghép hoàn hảo; đa diện cặp ghép |
| T-join polyhedron; $T$-cut | tập đa diện T-nối; $T$-lát cắt |
| edge cover polytope; spanning tree polytope | đa diện phủ cạnh; đa diện cây khung |
| odd cut inequality; blossom inequality | bất đẳng thức lát cắt lẻ; bất đẳng thức bông hoa |
| doubly stochastic matrix; permutation matrix | ma trận ngẫu nhiên kép; ma trận hoán vị |
| mixture (of matchings, of $T$-joins) | tổ hợp lồi |
| to glue two mixtures at a tight cut | dán hai tổ hợp lồi lại với nhau tại một lát cắt chặt |
| to shrink a side of a cut | co một phía của lát cắt thành một đỉnh |
| star of a vertex | hình sao của đỉnh |
| to leave a vertex free; heaviest, lightest matching | để một đỉnh tự do; cặp ghép nặng nhất, nhẹ nhất |
| facet of an edge, of a cut | mặt tối đa của cạnh, của lát cắt |
| up to a factor | sai khác một thừa số |
| extended formulation; its size; extension complexity | mô tả mở rộng; cỡ của nó; độ phức tạp mở rộng |
| slack matrix. Its entries are values, so độ hở and not biến bù (which stays for the slack variable of a row) | ma trận độ hở |
| nonnegative matrix; nonnegative rank | ma trận không âm; hạng không âm |
| shadow (of a body) | bóng |
| roof; slope; ridge | mái nhà; mái dốc; nóc |
| cutting loop; round; pivot | vòng lặp cắt; vòng; phép đổi cơ sở |
| tolerance | sai số cho phép |
| isolation lemma; weights isolate a matching; doubtful element | bổ đề cô lập; cách cho trọng số cô lập một cặp ghép; phần tử mập mờ |
| semidefinite program | bài toán quy hoạch nửa xác định |

Words from the pages of Chapter 7, for the later chapters:

| English | Vietnamese |
|---|---|
| totally unimodular; network matrix; interval matrix | unimodular hoàn toàn; ma trận mạng; ma trận khoảng, with the English words in brackets at the first use |
| submatrix; incidence matrix | ma trận con; ma trận liên thuộc |
| good coloring (of rows); coloring test; signed sum | cách tô màu tốt; phép thử tô màu; tổng có dấu |
| chain; chain of sets; antichain; ordered set | xích; xích tập hợp; phản xích; tập sắp thứ tự bộ phận |
| integer hull; integral (polyhedron); whole (corner, point) | bao nguyên; nguyên; nguyên |
| linear relaxation; Lagrangian relaxation; Lagrangian bound | bài toán nới lỏng tuyến tính; nới lỏng Lagrange; cận Lagrange |
| hard condition; easy condition | điều kiện khó; điều kiện dễ |
| Chvátal-Gomory cut; round (of cuts); first closure | nhát cắt Chvátal-Gomory; vòng; bao đóng thứ nhất |
| to round down; to cut off, to remove (a point) | làm tròn xuống; cắt bỏ, loại |
| cover, smallest cover (of a knapsack); cover inequality. Phủ đỉnh stays for the vertex cover | phủ, phủ cực tiểu; bất đẳng thức phủ |
| lifting; to lift; lifted cover | phép nâng; nâng; phủ đã nâng |
| clique inequality; odd cycle inequality | bất đẳng thức clique; bất đẳng thức chu trình lẻ |
| 0/1 program; 0/1 point | bài toán quy hoạch 0/1; điểm 0/1 |
| branch and cut; node (of the search tree); best solution so far | nhánh và cắt; nút; nghiệm tốt nhất |
| thing, weight, limit (of a knapsack); to fit | đồ vật, trọng lượng, giới hạn; vừa |
| slope (of a line); upper border | hệ số góc; đường biên trên |
| shift; pay; need (of people) | ca; tiền công; số người cần |

Words from the pages of Chapter 8, for the later chapters:

| English | Vietnamese |
|---|---|
| independent; dependent (set) | độc lập; phụ thuộc, as in D12. For vectors always độc lập tuyến tính; phụ thuộc tuyến tính |
| base (of a matroid); basis (of a vector space) | cơ sở; cơ sở của không gian vectơ, with the space named |
| circuit; cycle (of a graph) | mạch, with the English word in brackets at the first use; chu trình |
| rank (of a set); rank (of a matrix) | hạng của tập; hạng của ma trận |
| loop; coloop; parallel elements | phần tử khuyên; phần tử đối khuyên; phần tử song song |
| co-independent | đối độc lập |
| maximal, minimal (under inclusion); largest, smallest. A minimal face stays mặt cực tiểu, as in Chapter 2 | tối đại, tối tiểu; lớn nhất, nhỏ nhất |
| submodular | dưới môđun, with the English word in brackets at the first use |
| class, limit (of a partition matroid) | lớp, giới hạn |
| transversal matroid | matroid ngang, with the English words in brackets at the first use |
| common independent set; common base | tập độc lập chung; cơ sở chung |
| base polytope (of a matroid) | đa diện cơ sở |
| exchange graph; start, end | đồ thị trao đổi; phần tử xuất phát, phần tử đích |
| shortest path; shortcut; reached | đường đi ngắn nhất; lối tắt; tới được |
| chain of exchanges | chuỗi các phép trao đổi. Xích stays for the chain of sets |
| certificate | chứng chỉ |
| packing; covering (with bases, trees, forests) | xếp; phủ |
| disjoint spanning trees | các cây khung rời nhau, explained as đôi một không có cạnh chung |
| copy (of an element) | bản sao |
| union of matroids; union of sets | hợp của các matroid; hợp của các tập |
| independent representatives | các phần tử đại diện độc lập |
| question (to an oracle) | câu hỏi |
| matroid parity problem | bài toán chẵn lẻ trên matroid |
| tree with all colors | cây có đủ mọi màu |

Words from the pages of Chapter 9, for the later chapters:

| English | Vietnamese |
|---|---|
| submodular; supermodular; modular (function) | dưới môđun; trên môđun; môđun, each with the English word in brackets at the first use |
| extra value; extra cost | giá trị tăng thêm; chi phí tăng thêm |
| monotone; symmetric (function) | đơn điệu; đối xứng |
| coverage function; coverage problem | hàm phủ; bài toán phủ |
| polymatroid; base polytope | polymatroid; đa diện cơ sở |
| greedy vector; greedy choice | vectơ tham lam; cách chọn tham lam |
| rising order; falling order | thứ tự tăng dần; thứ tự giảm dần |
| tight (set) | chặt |
| Lovász extension; level set | mở rộng Lovász; tập mức |
| smallest set; smallest cut (of a function on sets) | tập có giá trị nhỏ nhất; lát cắt nhỏ nhất. Tập bé nhất, tập lớn nhất only for inclusion among the sets with the smallest value |
| certificate; bound | chứng chỉ; cận |
| minimum norm point; duality gap | điểm có chuẩn nhỏ nhất; khe đối ngẫu |
| rounding (from a point to a set) | phép làm tròn; sai số làm tròn for rounding errors |
| round (of a method); question; routine | vòng; câu hỏi; thủ tục |
| discrete separation theorem; separating function | định lý tách rời rạc; hàm tách |
| lattice of sets; closed under union | dàn tập hợp; đóng với phép hợp |
| share (of a cost); fair | cách chia; công bằng |
| entropy; joint value | entropy; bộ giá trị đồng thời |
| budget; quotient of extra value and cost | ngân sách; thương của giá trị tăng thêm và chi phí |
| valley; ridge (of a graph of a function) | thung lũng; sống núi |
| to merge (two elements into one); to contract (vertices) | gộp; co |
| project; machine; gain; loss; profit | dự án; máy; khoản thu; khoản lỗ; lợi nhuận |
| shop; block (of a town) | cửa hàng; ô phố |

Words from the pages of Chapter 10, for the later chapters:

| English | Vietnamese |
|---|---|
| to round; to round up; border (for rounding) | làm tròn; làm tròn lên; ngưỡng |
| pattern (of a proof, of a method) | mẫu chung |
| half-integral; halves; the part with halves | nửa nguyên; các giá trị một nửa; phần có các giá trị một nửa |
| set cover; cover; edge cover | phủ tập hợp; phủ; phủ cạnh |
| price (of an element); to offer | giá; đề nghị trả |
| dual fitting | phép khớp đối ngẫu, with the English word in brackets at the first use |
| clause; literal; truth values; satisfied, true (clause) | mệnh đề tuyển; literal; giá trị chân lý; được thỏa mãn, đúng, as in D12 and D14 |
| fair coin; to toss; expected weight, expected cost | đồng xu cân đối; tung; trọng số kỳ vọng, chi phí kỳ vọng |
| conditional expected value; to remove the coin | giá trị kỳ vọng có điều kiện; bỏ đồng xu |
| paid (vertex, edge, place); to pay; payment; share (of the opening cost) | được trả đủ; trả; khoản tiền; phần góp |
| last step; not needed | bước cuối; không cần thiết |
| moat; width; to cross; to grow | hào; bề rộng; vượt qua; lớn lên |
| active; passive (component) | hoạt động; không hoạt động |
| ends (of the pairs in a Steiner problem) | đỉnh bắt buộc, the word for terminal. Đầu mút stays for the ends of an edge |
| to separate a pair; speed; time, moment | tách một cặp; tốc độ; thời điểm |
| place (facility); client; opening cost; open place | địa điểm; khách hàng; chi phí mở; địa điểm mở |
| witness; conflict; phase; detour; common payer | nhân chứng; xung đột; pha; đường vòng; người trả tiền chung |
| machine; job; load; makespan | máy; việc; tải; thời gian hoàn thành, with the English word in brackets at the first use |
| split job; whole job | việc bị chia; việc nguyên |
| iterative rounding; requirement (of a pair) | phép làm tròn lặp, with the English word in brackets at the first use; yêu cầu |
| leader (among the clients); group | khách hàng đại diện; nhóm |
| limit (for all polynomial algorithms); hypothesis | giới hạn; giả thiết. Giới hạn here is not the limit of a sequence |
| unique games conjecture | giả thuyết trò chơi duy nhất, as in D14 |
| fire station; site; district; guard; ring road | trạm cứu hỏa; địa điểm; khu phố; người gác; đường vành đai |

Words from the pages of Chapter 11, for the later chapters:

| English | Vietnamese |
|---|---|
| random plane; angle; arrow | mặt phẳng ngẫu nhiên; góc; mũi tên |
| corner (of a convex body); corner (of a cube) | điểm cực biên; góc |
| to split; a split; side; to separate (an edge) | chia; cách chia; phía; tách |
| the program counts (a number for an edge); a clause counts | bài toán quy hoạch gán (giá trị …) cho (một cạnh); mệnh đề tuyển được tính là |
| table of inner products; quadratic form | bảng các tích trong; dạng toàn phương |
| weighted degree; weighted Laplacian | bậc có trọng số; ma trận Laplace có trọng số |
| eigenvalue bound | cận theo trị riêng lớn nhất |
| in the mean; the promise (of a theorem); to promise | tính trung bình; mức bảo đảm; bảo đảm |
| loss (of a rounding); gain (of groups) | phần mất; lợi ích |
| low-rank factor; row step; pivot | thừa số có hạng thấp; bước theo hàng; phần tử trụ |
| certificate; to repair (a certificate); solver | chứng chỉ; sửa; chương trình giải |
| coloring with three colors; bad edge; region | cách tô ba màu; cạnh xấu; vùng |
| clause; truth value; switch; wish | mệnh đề tuyển; giá trị chân lý; công tắc; nguyện vọng |
| half circle (the arc); half circle (shaded) | nửa đường tròn; nửa hình tròn |
| polar coordinates; joint density; pseudorandom | tọa độ cực; mật độ đồng thời; giả ngẫu nhiên |
| second moment; fourth moment; sign pattern | mômen bậc hai; mômen bậc bốn; mẫu dấu |
| projection matrix; test of Weierstrass | ma trận chiếu; tiêu chuẩn Weierstrass |
| unique games conjecture | giả thuyết trò chơi duy nhất (unique games conjecture) |
| cut norm; correlation clustering | chuẩn lát cắt (cut norm), as in D7; phân cụm theo tương quan (correlation clustering) |
| theta number; perfect graph; sums of squares | số theta (theta number); đồ thị hoàn hảo; các tổng bình phương |
| triangle inequalities; postulate of Bertrand | bất đẳng thức tam giác; định đề Bertrand |
| Petersen, Grötzsch, Clebsch graph | đồ thị Petersen, Grötzsch, Clebsch |

Words from the pages of Chapter 12:

| English | Vietnamese |
|---|---|
| round trip; trip; tour; closed walk; walk | chuyến đi vòng; chuyến đi; lộ trình; hành trình khép kín; hành trình |
| Euler circuit; Euler walk from s to t | chu trình Euler (always with "Euler"); đường đi Euler từ s đến t |
| shortcut; doubled tree; star with a rim | lối tắt; cây được nhân đôi; hình sao có vành |
| nearest neighbor rule; nearest insertion | quy tắc láng giềng gần nhất; quy tắc chèn gần nhất |
| disk; ring; moat | hình tròn; vành; hào, cái hào |
| subtour polytope; degree equations; cut inequality | đa diện lộ trình con; các phương trình bậc; bất đẳng thức lát cắt |
| prism; (a graph) stretched; zigzag path; strip (of trees) | hình lăng trụ; kéo dài; đường đi zíc zắc; dải các cây |
| special town, special vertex; popular; price of a town | thị trấn đặc biệt, đỉnh đặc biệt; được chuộng; giá của thị trấn |
| ascent (with one-trees); to climb; step length | phép leo; leo lên; độ dài bước |
| 4/3 conjecture; bridge | Giả thuyết 4/3; cây cầu |
| wrong (town, parity); to repair | sai, có tính chẵn lẻ sai; sửa |
| costs with a direction; one-way road | chi phí có chiều; đường một chiều |
| cycle cover; round (of the method) | phủ chu trình; vòng |
| gain (below 3/2) | phần lợi |
| claim (in a preprint); preprint; refereed; without a referee | tuyên bố; bản thảo; đã qua bình duyệt; chưa qua bình duyệt |
| node; to close a node; best tour so far | nút; đóng một nút; lộ trình đang có |
| changes of two pairs | các phép đổi hai cặp |
| comb; handle; tooth | cái lược; cán; răng |
| depth-first search; back edge; upper end | phép tìm kiếm theo chiều sâu; cạnh ngược; đầu trên |
| crossing (of two segments); piece of a line; double piece | chỗ cắt nhau; đoạn; đoạn kép |
| pseudometric space; sublist | không gian giả mêtric; danh sách con |

Chapter titles: 1 Các bài toán đồ thị và thế nào là một thuật toán tốt; 2 Tập đa diện và tính đối ngẫu của quy hoạch tuyến tính; 3 Đường đi ngắn nhất và cây khung; 4 Luồng và lát cắt; 5 Cặp ghép và thuật toán Edmonds; 6 Đa diện cặp ghép; 7 Tính unimodular hoàn toàn và các bài toán quy hoạch nguyên; 8 Tối ưu hóa trên matroid và giao của hai matroid; 9 Hàm dưới môđun; 10 Làm tròn nghiệm quy hoạch tuyến tính và phương pháp gốc-đối ngẫu; 11 Quy hoạch nửa xác định và thuật toán Goemans-Williamson; 12 Bài toán người du lịch.

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | combinatorial optimization problem; strongly polynomial algorithm; good characterization | bài toán tối ưu tổ hợp; thuật toán đa thức mạnh; đặc trưng tốt |
| 1 | relaxation; metric closure of a graph; fully polynomial time approximation scheme | bài toán nới lỏng; bao đóng mêtric của đồ thị; sơ đồ xấp xỉ hoàn toàn đa thức, with sơ đồ xấp xỉ as in D14 |
| 2 | incidence vector; valid inequality; face of a polyhedron; facet | vectơ liên thuộc; bất đẳng thức hợp lệ; mặt của tập đa diện; mặt tối đa |
| 2 | integral polyhedron; totally dual integral system; separation problem; ellipsoid method | tập đa diện nguyên; hệ nguyên đối ngẫu hoàn toàn; bài toán tách; phương pháp ellipsoid |
| 3 | feasible potential; A* search; minimum mean cycle | thế chấp nhận được; tìm kiếm A*; chu trình có trung bình nhỏ nhất |
| 3 | spanning tree polytope; cut relaxation; minimum cost arborescence | đa diện cây khung; bài toán nới lỏng theo lát cắt; cây có hướng từ gốc có chi phí nhỏ nhất |
| 4 | flow decomposition; push-relabel algorithm; minimum cost flow | sự phân tích luồng; thuật toán đẩy và gán nhãn lại; luồng có chi phí nhỏ nhất |
| 4 | Gomory-Hu tree; global minimum cut; random contraction algorithm | cây Gomory-Hu; lát cắt cực tiểu toàn cục; thuật toán co ngẫu nhiên |
| 5 | Hungarian method; minimum cost perfect matching; odd cut | phương pháp Hungary; cặp ghép hoàn hảo có chi phí nhỏ nhất; lát cắt lẻ |
| 5 | weighted blossom algorithm; T-join; Chinese postman problem | thuật toán bông hoa có trọng số; T-nối; bài toán người đưa thư Trung Hoa |
| 6 | perfect matching polytope; matching polytope; doubly stochastic matrix; Birkhoff-von Neumann theorem | đa diện cặp ghép hoàn hảo; đa diện cặp ghép; ma trận ngẫu nhiên kép; định lý Birkhoff-von Neumann |
| 6 | blossom inequality; extended formulation; extension complexity; T-join polyhedron | bất đẳng thức bông hoa; mô tả mở rộng; độ phức tạp mở rộng; tập đa diện T-nối |
| 7 | integer linear program; integer hull; totally unimodular matrix; network matrix | bài toán quy hoạch nguyên; bao nguyên; ma trận unimodular hoàn toàn; ma trận mạng |
| 7 | Chvátal-Gomory cut; cutting-plane method; cover inequality | nhát cắt Chvátal-Gomory; phương pháp mặt phẳng cắt; bất đẳng thức phủ |
| 7 | Lagrangian relaxation; branch and cut | nới lỏng Lagrange; nhánh và cắt |
| 8 | rank function of a matroid; circuit of a matroid; dual matroid; minor of a matroid | hàm hạng của matroid; mạch của matroid; matroid đối ngẫu; minor của matroid |
| 8 | partition matroid; matroid polytope; matroid intersection | matroid phân hoạch; đa diện matroid; giao của hai matroid |
| 8 | matroid union; arboricity; weight splitting | hợp của các matroid; số rừng phủ; phép tách trọng số |
| 9 | submodular function; base polytope; polymatroid; Lovász extension | hàm dưới môđun; đa diện cơ sở; polymatroid; mở rộng Lovász |
| 9 | submodular function minimization; minimum norm point; discrete separation theorem | cực tiểu hóa hàm dưới môđun; điểm có chuẩn nhỏ nhất; định lý tách rời rạc |
| 10 | set cover problem; half-integrality; dual fitting; randomized rounding | bài toán phủ tập hợp; tính nửa nguyên; phép khớp đối ngẫu; phép làm tròn ngẫu nhiên hóa |
| 10 | maximum satisfiability problem; primal-dual method | bài toán thỏa được cực đại; phương pháp gốc-đối ngẫu |
| 10 | Steiner tree; Steiner forest; facility location problem | cây Steiner; rừng Steiner; bài toán đặt cơ sở phục vụ |
| 11 | vector program; random hyperplane rounding; low-rank solution; vector coloring | bài toán quy hoạch vectơ; phép làm tròn bằng siêu phẳng ngẫu nhiên; nghiệm hạng thấp; phép tô màu vectơ |
| 12 | metric travelling salesman problem; Christofides-Serdyukov algorithm; subtour relaxation | bài toán người du lịch mêtric; thuật toán Christofides-Serdyukov; bài toán nới lỏng theo lộ trình con |
| 12 | one-tree; Held-Karp bound; asymmetric travelling salesman problem | 1-cây; cận Held-Karp; bài toán người du lịch không đối xứng |

Volumes named in the front and back matter: C4 Tối ưu hóa; D3 Lý thuyết đồ thị; D1 Toán rời rạc; D12 Thuật toán; A1 Đại số tuyến tính; P1 Xác suất; C32 Quy hoạch nửa xác định và tổng bình phương; C33 Quy hoạch nguyên; C34 Thiết kế cơ chế; D13 Tập sắp thứ tự, dàn và matroid; D14 Độ phức tạp tính toán; D15 Thuật toán ngẫu nhiên hóa; P8 Xác suất nhiều chiều.

### 5.47 Model theory (F8)

These words were decided from the plan (docs/plan/85_f8.md) and compared with the registry and with the Vietnamese pages of F2, F3, F9 and A5. They hold for the whole volume. The words of F2, F3 and A5 stay. When a chapter makes a word a registry concept, the registry term rules. The title of the volume is Lý thuyết mô hình, as the where-next page of A5 has it.

These words have no firm source and wait for a native reader (#2560): expansion of a structure, indiscernible, imaginary element, omitted type, isolated type, heir and coheir, dividing, forking, totally transcendental, age of a structure, ultrahomogeneous, pregeometry, pseudofinite, existentially closed, model companion and o-minimal. The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| universe (of a structure); size; element; tuple | miền, as in F2; cỡ; phần tử; bộ. Lực lượng stays for the cardinality of a plain set |
| extension; expansion; reduct | mở rộng, which adds elements; mở rộng ngôn ngữ, which adds symbols; thu hẹp, as in F2. Mở rộng alone is always an extension |
| type (of an element, over a set) | kiểu; kiểu trên $A$. F7 has the same word for the types of type theory, and F8 never uses it in that sense. Kiểu chính is the principal type of F7 |
| to realize; to omit (a type) | thực hiện; bỏ qua: mô hình thực hiện kiểu $p$, mô hình bỏ qua kiểu $p$ |
| isolated type; to isolate | kiểu cô lập; cô lập. A type is a point of the space of types, and this is the isolated point of topology, điểm cô lập |
| saturated; homogeneous; universal (model) | bão hòa; thuần nhất; phổ dụng |
| universal theory; inductive theory | lý thuyết phổ dụng, from lượng từ phổ dụng; lý thuyết quy nạp. A universal model is mô hình phổ dụng, and the noun shows which one it is |
| prime model; atomic model; atomic formula | mô hình nguyên tố; mô hình nguyên tử; công thức nguyên tử |
| categorical (in a size) | lý thuyết phạm trù ở cỡ $\kappa$, as in F2: có đúng một mô hình cỡ $\kappa$, sai khác một đẳng cấu |
| algebraic closure; definable closure (in a structure) | bao đóng đại số; bao đóng định nghĩa được. The text adds trong một cấu trúc where the algebraic closure of a field is near |
| imaginary element; elimination of imaginaries | phần tử ảo; khử phần tử ảo. The imaginary unit of $\mathbb{C}$ does not occur in the same sentence |
| indiscernible | không phân biệt được: dãy không phân biệt được |
| random graph | đồ thị ngẫu nhiên. D4 has đồ thị Rado for the same graph, and the text says so once. The random graphs of D4 have an adjective: nhị thức, đều |
| amalgamation; joint embedding; age | tính chất hợp nhất; tính chất nhúng chung; tuổi |
| rank; degree (of Morley) | hạng Morley; bậc Morley. Hạng lượng từ is the quantifier rank of F2 |
| strongly minimal; minimal; o-minimal | cực tiểu mạnh; cực tiểu; o-cực tiểu |
| dimension; basis; independent | số chiều; cơ sở; độc lập |
| pregeometry; matroid | tiền hình học; matroid. A finite pregeometry is a matroid of D12 |
| stable; order property; strict order property | ổn định; tính chất thứ tự; tính chất thứ tự chặt |
| to divide; to fork; to be independent over | chia trên $A$; rẽ nhánh trên $A$; độc lập trên $\mathfrak{M}$. Chia hết stays for numbers. Phân nhánh stays for the ramification of a map or an extension |
| real closed; formally real | đóng thực: trường đóng thực; thực hình thức: trường thực hình thức |
| nonstandard; standard part; infinitesimal | không chuẩn; phần chuẩn; vô cùng bé |
| cell; cell decomposition | ô, as in dán một ô of G5; phân tích ô |
| sentence; formula without quantifiers; witness; parameter | câu; công thức không có lượng từ; nhân chứng; tham số |
| claim (a result that is only a preprint) | tuyên bố |
| spectrum (of a theory) | phổ. Phổ of an operator or of a ring never occurs near it |
| closure operator; finite character | toán tử bao đóng; tính hữu hạn |
| sort; real element; code | loại; phần tử thực, and the text says once that it has no link with số thực; mã |
| next element (in a discrete order); neighbors | điểm kề sau; hai điểm kề nhau |
| dyadic rational number; end point | số nhị phân hữu hạn; điểm biên |
| suborder; directed family; extension of arithmetic | thứ tự con; họ có hướng; mở rộng số học |
| amalgam; elementary amalgamation; joint consistency | cấu trúc hợp nhất; phép hợp nhất sơ cấp; tính phi mâu thuẫn chung, with the consistency of F2 |
| coloring of a graph | cách tô màu |
| linear extension of an order; invariant order; torsion-free | mở rộng tuyến tính của một thứ tự; thứ tự bất biến; không xoắn, as in A3 |
| universal sentence; existential sentence; positive sentence | câu phổ dụng; câu tồn tại; câu dương |
| interpolant | câu nội suy |
| internal (set, element) | nội tại, as in F2 and F3 |
| partner (in a back and forth) | phần tử tương ứng |
| isomorphism class | lớp đẳng cấu |
| transfer principle | nguyên lý chuyển |
| infinitely near (hyperreal numbers) | gần nhau vô hạn |
| under the continuum hypothesis | dưới giả thuyết continuum |
| coloured box (in a table) | ô được tô màu |
| test point (Cooper's algorithm) | điểm thử |
| gap (between intervals) | khe |
| half-line | nửa đường thẳng |
| model completion | bổ sung mô hình |
| to lie strictly between | nằm hẳn giữa |
| pseudo-division; pseudo-remainder | phép giả chia; giả dư |
| perfect closure; purely inseparable | bao đóng hoàn chỉnh; thuần túy không tách được |
| piecewise rational; cofinite | hữu tỉ từng mảnh; có phần bù hữu hạn |
| shadow (the image of a set under a projection) | cái bóng |
| Sturm chain; sign table | dãy Sturm; bảng dấu |
| cone (of an order); ordered domain | nón; miền nguyên sắp thứ tự |
| clopen; totally disconnected; totally separated | vừa mở vừa đóng; hoàn toàn không liên thông; hoàn toàn tách được |
| ultrahomogeneous; partial elementary map | siêu thuần nhất; ánh xạ sơ cấp bộ phận |
| small set; orbit; cofinality | tập nhỏ; quỹ đạo; độ đồng cuối |
| discrete order; prime cone; back and forth | thứ tự rời rạc; nón nguyên tố; phép tiến lùi |
| pattern, order pattern; piece (of a model); perfect set | mẫu, mẫu thứ tự; mảnh; tập hoàn hảo |
| infinitary logic; descriptive set theory; inclusion-exclusion principle | logic vô hạn; lý thuyết tập hợp mô tả; nguyên lý bù trừ |
| proper elementary end extension; standard part; level (of a tree) | mở rộng cuối sơ cấp thực sự; phần chuẩn; mức |
| tournament; oriented graph; directed graph; cyclic triangle | giải đấu; đồ thị định hướng; đồ thị có hướng; tam giác vòng |
| digit graph; flow (of a topological group); extremely amenable | đồ thị chữ số; dòng; cực kỳ amenable |
| exchange property; finite character; linear span; transcendence degree | tính chất trao đổi; tính hữu hạn; bao tuyến tính; bậc siêu việt |
| stabilizer; centralizer; coset; descending chain | nhóm con ổn định; nhóm con tâm hóa; lớp kề; dãy giảm |
| separably closed; superstable; definable in families | đóng tách được; siêu ổn định; định nghĩa được theo họ |
| to stretch (a sequence of indiscernibles); careful extension; constructed set | kéo dãn; mở rộng cẩn thận; tập được dựng |
| division ring; incidence relation; full model; threshold | vành chia; quan hệ liên thuộc; mô hình đầy; ngưỡng |
| abstract elementary class; copy (of a tuple, a pair or a chain) | lớp sơ cấp trừu tượng; bản sao |
| to shatter (a set); neighbor (of a vertex); half graph | phá vỡ hoàn toàn; đỉnh kề; nửa đồ thị |
| staircase (in a picture); small doubling | hình bậc thang; hệ số nhân đôi nhỏ |
| normality (of forking); distal structure | tính chuẩn tắc; cấu trúc distal |
| restricted analytic function; algebraic part (of a set) | hàm giải tích hạn chế; phần đại số |
| cylindrical algebraic decomposition; sample point | phân hoạch đại số hình trụ; điểm mẫu |
| open core; refinement (of a cell decomposition) | lõi mở; phép làm mịn |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | expansion of a structure; reduct of a structure; atomic diagram; elementary diagram | mở rộng ngôn ngữ của một cấu trúc; thu hẹp của một cấu trúc; sơ đồ nguyên tử; sơ đồ sơ cấp |
| 1 | partial elementary map; elementary chain; definable closure; algebraic closure in a structure | ánh xạ sơ cấp bộ phận; xích sơ cấp; bao đóng định nghĩa được; bao đóng đại số trong một cấu trúc |
| 1 | imaginary element; elimination of imaginaries | phần tử ảo; khử phần tử ảo |
| 2 | universal theory; inductive theory; orderable group | lý thuyết phổ dụng; lý thuyết quy nạp; nhóm sắp thứ tự được |
| 2 | explicit definition; implicit definition; Beth definability theorem | định nghĩa tường minh; định nghĩa ẩn; định lý Beth về tính định nghĩa được |
| 2 | infinite Ramsey theorem; indiscernible sequence | định lý Ramsey vô hạn; dãy không phân biệt được |
| 3 | ultrapower; regular ultrafilter; countably incomplete ultrafilter | siêu lũy thừa; siêu lọc chính quy; siêu lọc không đầy đủ đếm được |
| 3 | pseudofinite structure; pseudofinite field; nonstandard real numbers; standard part | cấu trúc giả hữu hạn; trường giả hữu hạn; số thực không chuẩn; phần chuẩn |
| 4 | model complete theory; existentially closed structure; model companion | lý thuyết đầy đủ theo mô hình; cấu trúc đóng tồn tại; bạn mô hình |
| 4 | ordered divisible abelian group; primitive formula | nhóm abel chia được có thứ tự; công thức nguyên thủy |
| 5 | Lefschetz principle; Ax-Grothendieck theorem | nguyên lý Lefschetz; định lý Ax-Grothendieck |
| 6 | formally real field; real closed field; real closure; Sturm's theorem | trường thực hình thức; trường đóng thực; bao đóng thực; định lý Sturm |
| 6 | semialgebraic set; Tarski-Seidenberg theorem; Hilbert's seventeenth problem | tập nửa đại số; định lý Tarski-Seidenberg; bài toán thứ mười bảy của Hilbert |
| 7 | partial type; complete type; realized type; space of types | kiểu bộ phận; kiểu đầy đủ; kiểu được thực hiện; không gian kiểu |
| 7 | saturated model; homogeneous model; universal model; big model | mô hình bão hòa; mô hình thuần nhất; mô hình phổ dụng; mô hình lớn |
| 8 | isolated type; omitted type; omitting types theorem | kiểu cô lập; kiểu bị bỏ qua; định lý bỏ qua kiểu |
| 8 | prime model; atomic model; small theory | mô hình nguyên tố; mô hình nguyên tử; lý thuyết nhỏ |
| 8 | Ryll-Nardzewski theorem; Vaught's conjecture; end extension | định lý Ryll-Nardzewski; giả thuyết Vaught; mở rộng cuối |
| 9 | age of a structure; hereditary property; joint embedding property; amalgamation property | tuổi của một cấu trúc; tính chất di truyền; tính chất nhúng chung; tính chất hợp nhất |
| 9 | ultrahomogeneous structure; Fraïssé class; Fraïssé limit | cấu trúc siêu thuần nhất; lớp Fraïssé; giới hạn Fraïssé |
| 9 | random graph; Henson graph; extension axiom; zero-one law for first-order logic | đồ thị ngẫu nhiên; đồ thị Henson; tiên đề mở rộng; luật 0-1 của logic bậc nhất |
| 10 | Morley rank; Morley degree; ω-stable theory; totally transcendental theory | hạng Morley; bậc Morley; lý thuyết ω-ổn định; lý thuyết siêu việt hoàn toàn |
| 10 | minimal definable set; strongly minimal set; pregeometry; connected component of a definable group | tập định nghĩa được cực tiểu; tập cực tiểu mạnh; tiền hình học; thành phần liên thông của một nhóm định nghĩa được |
| 11 | Skolem expansion; Ehrenfeucht-Mostowski model; Vaughtian pair | mở rộng Skolem; mô hình Ehrenfeucht-Mostowski; cặp Vaught |
| 11 | prime model over a set; uncountably categorical theory; Morley's categoricity theorem | mô hình nguyên tố trên một tập; lý thuyết phạm trù ở các cỡ không đếm được; định lý phạm trù của Morley |
| 12 | order property; stable formula; stable theory; φ-type | tính chất thứ tự; công thức ổn định; lý thuyết ổn định; φ-kiểu |
| 12 | definable type; heir; coheir; dividing; forking | kiểu định nghĩa được; kiểu thừa kế; kiểu đối thừa kế; sự chia; sự rẽ nhánh |
| 12 | independence over a model; independence property; strict order property | tính độc lập trên một mô hình; tính chất độc lập; tính chất thứ tự chặt |
| 13 | o-minimal structure; definable choice; monotonicity theorem | cấu trúc o-cực tiểu; phép chọn định nghĩa được; định lý đơn điệu |
| 13 | cell in an o-minimal structure; cell decomposition; definably connected set | ô trong một cấu trúc o-cực tiểu; phân tích ô; tập liên thông định nghĩa được |
| 13 | dimension of a definable set; Euler characteristic of a definable set | số chiều của một tập định nghĩa được; đặc trưng Euler của một tập định nghĩa được |

Volumes named in the front and back matter: F2 Logic; F3 Lý thuyết tập hợp; A5 Lý thuyết Galois; F5 Tính toán được; F7 Lý thuyết kiểu; F9 Phương pháp forcing; F13 Lý thuyết chứng minh; F18 Tính o-cực tiểu và hình học Diophantus; F19 Tính ổn định và tân ổn định; A7 Đại số giao hoán; G7 Đa tạp đại số; T7 Dạng modula; D7 Tổ hợp cực trị.

### 5.48 Cryptography (C9)

These words come from Chapters 1 to 11 and were compared with the registry and with the Vietnamese pages of A5, D5, D14, P1 and T2. They hold for the whole volume. When a chapter makes a word a registry concept, the registry term rules.

Words that need a choice:

| English | Vietnamese |
|---|---|
| encryption; decryption | mã hóa; giải mã |
| cipher; stream cipher; block cipher | hệ mã; mã dòng; mã khối. Mã alone is a code in D5 |
| plaintext; ciphertext; message | bản rõ; bản mã; thông điệp |
| pad; padding | dãy đệm, the bits that are added; phần đệm, the bytes that fill up the last block. The two words are never mixed |
| oracle; padding oracle | máy tiên tri; máy kiểm tra phần đệm |
| to order a ciphertext; challenge ciphertext | đặt lấy bản mã; bản mã thách đấu |
| mode of operation; counter; initial value | chế độ hoạt động; bộ đếm; giá trị khởi đầu |
| round; round key; key schedule | vòng; khóa vòng; lịch khóa |
| quarter round; column round; diagonal round | phần tư vòng; vòng cột; vòng chéo |
| difference; table of differences; trail; active S-box | hiệu; bảng hiệu; vết; hộp S hoạt động. The difference is an xor |
| malleable; authentication; tag | dễ uốn; xác thực; thẻ xác thực |
| search for the key; plain search; candidate | tìm khóa; tìm vét cạn; ứng viên |
| primitive | thành phần cơ sở |
| codebook (table of pairs) | bảng đối chiếu. The mode electronic codebook keeps its English name |
| forgery; to forge | giả mạo, for the noun and the verb |
| lazy table | bảng lười |
| second preimage resistance; derived key | tính kháng va chạm yếu; khóa dẫn xuất |
| absorbing; squeezing | hấp thụ; vắt |
| proof of membership (in a Merkle tree) | bằng chứng thuộc tập |
| encapsulation; to encapsulate, to decapsulate | bản đóng gói, for the text that carries the key; đóng gói, mở gói |
| textbook RSA | RSA sách giáo khoa; RSA dạng sách giáo khoa at the first place |
| running key; CRT form | khóa mẫu; dạng phần dư Trung Hoa |
| factor of $N$; factor of a product | nhân tử; thừa số |
| smooth number; factor base | số trơn; cơ sở nhân tử |
| union bound | cận hợp |
| random oracle; the oracle | tiên tri ngẫu nhiên, for the model and its function; máy tiên tri, for the box that answers queries, as in Chapter 4 |
| RSA mechanism; encapsulation; decapsulation query | cơ chế RSA; bản đóng gói; truy vấn mở gói |
| padding of RSA; encoding (of a standard); encoded block | phần đệm, as for a block cipher; cách mã hóa dữ liệu (encoding); khối kết quả của cách mã hóa dữ liệu (encoded block). Mã hóa alone is encryption |
| mask; mask generation function; seed; data block; label | mặt nạ; hàm sinh mặt nạ; hạt giống; khối dữ liệu; nhãn |
| tight reduction; to lose a square | phép quy dẫn chặt; mất một bình phương |
| plaintext awareness; partial-domain one-way | tính nhận biết bản rõ; một chiều trên một phần miền. The English stays in brackets at the first place |
| rail (of a Feistel picture); entry (of a lazy table) | nhánh; ô |
| fact (of the random oracle model) | sự kiện. Biến cố stays the event of a probability space |
| real world; random world | thế giới thật; thế giới ngẫu nhiên |
| transcript | bản ghi |
| description of a group; encoding of a group | bộ mô tả; phép gán mã |
| pairing | cặp ghép |
| heuristic argument | lập luận kinh nghiệm |
| tame kangaroo; wild kangaroo; trap | con chuột túi thuần; con chuột túi hoang; bẫy |
| validation of a public key | kiểm tra tính hợp lệ của khóa công khai. The word xác thực is kept for authentication |
| filter sequence; signed window | dãy lọc; cửa sổ có dấu |
| twisted Edwards curve; Edwards sum | đường cong Edwards xoắn; tổng Edwards |
| masking vector | vectơ che |
| tower number field sieve | sàng trường số tháp mở rộng |
| signer; checker (of a signature) | người ký; bên kiểm tra |
| prover; verifier; challenger | bên chứng minh; bên kiểm chứng; người thách đấu |
| commitment, challenge, answer (in a protocol) | cam kết; câu thách đấu; câu trả lời |
| salt; seed; stateful scheme | muối; hạt giống; lược đồ có trạng thái |
| rogue key; misbinding attack | khóa gian lận; tấn công gắn sai danh tính |
| key share (in TLS) | phần chia sẻ |
| statistical distance; view | khoảng cách thống kê; khung nhìn |
| knowledge error; rewinding access | sai số tri thức; quyền truy cập tua lại |
| argument; succinct argument; range proof | lập luận; lập luận cô đọng; chứng minh khoảng |
| algebraic group model | mô hình nhóm đại số |
| negacyclic convolution; centered representative; transformed domain | tích phản vòng; đại diện căn giữa; miền đã biến đổi |
| module lattice; width (of a normal law) | dàn môđun; độ rộng |
| instance (of a problem) | đầu vào của bài toán, never trường hợp |
| encapsulation key; decapsulation key; implicit rejection | khóa đóng gói; khóa mở gói; bác bỏ ngầm |
| rejection (of a try of the signer); rejection sampling; hint | phép loại bỏ; lấy mẫu loại bỏ; gợi ý |
| randomizer; context string | giá trị ngẫu nhiên hóa; chuỗi ngữ cảnh |
| hypertree; layer (of a hypertree) | siêu cây; tầng |
| security category (of NIST); round (of the NIST process) | hạng, hạng an toàn; vòng |
| certificate chain; learning parity with noise | chuỗi chứng chỉ; học chẵn lẻ có nhiễu |
| good basis; bad basis; cell (of a basis); tiling | cơ sở tốt; cơ sở xấu; ô; lát kín |
| transference bounds; successive minima | các cận chuyển đổi, with the English in brackets at the first place; các cực tiểu liên tiếp |
| disc (of Blichfeldt's lemma) | đĩa, as in T2 |
| fact 1, 2, 3 (of Section 10.3); Fact A, B, C (of Section 10.8) | điều 1, 2, 3; Kết quả A, B, C. Sự kiện stays the fact of the random oracle model |
| size condition; Lovász condition; swap | điều kiện kích thước; điều kiện Lovász; đổi chỗ |
| target point; approximation factor; promise (of a gap problem) | điểm đích; hệ số xấp xỉ; lời hứa |
| noise; margin; batch (of samples) | nhiễu; khoảng dư; lô mẫu |
| Gaussian elimination; subset sum; knapsack cipher | phép khử Gauss; bài toán tổng tập con; hệ mã cái túi |
| hybrid argument; distinguisher; non-negligible | lập luận lai; bộ phân biệt; không phải là không đáng kể |
| superposition; amplitude; quantum Fourier transform | chồng chập, as in Chapter 6; biên độ; phép biến đổi Fourier lượng tử |
| predictor; inverter | bộ dự đoán; bộ nghịch đảo |
| advantage; loss (of a reduction) | lợi thế; độ hao hụt |
| stretch (of a generator); state; output bit | độ giãn; trạng thái; bit đầu ra |
| fair bits; uniform | bit cân đối; phân phối đều |
| hybrid (one distribution of a hybrid argument) | biến lai |
| inversion game; preimage | trò chơi nghịch đảo; nghịch ảnh |
| hard-core predicate; decoder (of Goldreich and Levin) | vị từ lõi cứng; bộ giải mã. Here the decoder finds a preimage, it does not decrypt |
| votes; majority | phiếu; đa số |
| keyed function; inverse query | hàm có khóa; truy vấn ngược |
| round function; exchange of the halves | hàm vòng; phép đổi chỗ hai nửa |
| taps (of a shift register); feedback polynomial | các ô trích; đa thức phản hồi |
| toy modulus; unit (of the integers modulo $N$) | môđun đồ chơi; phần tử khả nghịch |
| involution; unpredictable generator | phép đối hợp; bộ sinh không dự đoán được |
| modulo $N$ | modulo $N$, not theo môđun $N$ |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 2 | secure pseudorandom generator; one-way function; one-way permutation | bộ sinh giả ngẫu nhiên an toàn; hàm một chiều; hoán vị một chiều |
| 2 | hard-core bit; next-bit test; Blum-Blum-Shub generator | bit lõi cứng; phép thử bit kế tiếp; bộ sinh Blum-Blum-Shub |
| 2 | pseudorandom function; GGM tree | hàm giả ngẫu nhiên; cây GGM |
| 2 | pseudorandom permutation; switching lemma for permutations; Feistel network | hoán vị giả ngẫu nhiên; bổ đề chuyển đổi cho hoán vị; mạng Feistel |
| 3 | stream cipher; nonce; chosen-plaintext security | mã dòng; số dùng một lần; độ an toàn trước tấn công chọn bản rõ |
| 3 | block cipher; AES; S-box; branch number | mã khối; AES; hộp S; số nhánh |
| 3 | cipher block chaining; counter mode | chế độ xích các khối mã; chế độ bộ đếm |
| 3 | chosen-ciphertext security; padding oracle attack | độ an toàn trước tấn công chọn bản mã; tấn công dùng máy kiểm tra phần đệm |
| 3 | meet-in-the-middle attack; differential cryptanalysis | tấn công gặp nhau ở giữa; thám mã vi sai |
| 4 | message authentication code; unforgeability under chosen messages | mã xác thực thông điệp; tính không thể giả mạo dưới thông điệp được chọn |
| 4 | polynomial authentication code; HMAC; authenticated encryption | mã xác thực đa thức; HMAC; mã hóa có xác thực |
| 4 | collision resistance; birthday attack; random oracle model | tính kháng va chạm; tấn công ngày sinh; mô hình tiên tri ngẫu nhiên |
| 4 | Merkle-Damgård construction; length extension attack | cấu trúc Merkle-Damgård; tấn công mở rộng độ dài |
| 4 | sponge construction; Merkle tree | cấu trúc bọt biển; cây Merkle |
| 5 | public-key encryption scheme; key encapsulation mechanism | hệ mã hóa khóa công khai; cơ chế đóng gói khóa |
| 5 | hybrid encryption; trapdoor permutation; RSA problem | mã hóa lai; hoán vị cửa sập; bài toán RSA |
| 5 | Wiener's attack; quadratic sieve | tấn công Wiener; sàng bậc hai |
| 5 | Rabin cryptosystem; Goldwasser-Micali cryptosystem | hệ mật Rabin; hệ mật Goldwasser-Micali |
| 5 | quadratic residuosity assumption | giả thiết thặng dư bậc hai |
| 5 | OAEP (optimal asymmetric encryption padding) | OAEP (phần đệm mã hóa bất đối xứng tối ưu) |
| 6 | computational Diffie-Hellman problem; decisional Diffie-Hellman problem | bài toán Diffie-Hellman tính toán; bài toán Diffie-Hellman quyết định |
| 6 | man-in-the-middle attack; random self-reduction | tấn công người đứng giữa; phép tự quy dẫn ngẫu nhiên |
| 6 | ElGamal encryption; Cramer-Shoup cryptosystem | mã hóa ElGamal; hệ mật Cramer-Shoup |
| 6 | generic group model; kangaroo method; index calculus | mô hình nhóm tổng quát; phương pháp chuột túi; phương pháp tính chỉ số |
| 7 | Edwards curve; Montgomery form of a curve | đường cong Edwards; dạng Montgomery của đường cong |
| 7 | invalid curve attack; anomalous curve; MOV attack | tấn công đường cong không hợp lệ; đường cong dị thường; tấn công MOV |
| 7 | embedding degree; distortion map; pairing-friendly curve | bậc nhúng; ánh xạ biến dạng; đường cong thân thiện với cặp ghép |
| 7 | bilinear Diffie-Hellman problem; identity-based encryption | bài toán Diffie-Hellman song tuyến tính; mã hóa dựa trên định danh |
| 7 | supersingular isogeny graph | đồ thị đẳng giống siêu kỳ dị |
| 8 | digital signature; Lamport signature; Winternitz signature | chữ ký số; chữ ký Lamport; chữ ký Winternitz |
| 8 | full-domain hash; identification scheme; forking lemma | băm toàn miền; lược đồ định danh; bổ đề rẽ nhánh |
| 8 | Schnorr signature; EdDSA; BLS signature; aggregate signature | chữ ký Schnorr; chữ ký EdDSA; chữ ký BLS; chữ ký gộp |
| 8 | public-key certificate; forward secrecy | chứng chỉ khóa công khai; bí mật chuyển tiếp |
| 9 | interactive proof; soundness error; simulator | chứng minh tương tác; sai số đúng đắn; bộ mô phỏng |
| 9 | zero-knowledge proof; proof of knowledge; knowledge extractor | chứng minh không tiết lộ tri thức; chứng minh tri thức; bộ trích xuất tri thức |
| 9 | commitment scheme; Pedersen commitment; polynomial commitment | lược đồ cam kết; cam kết Pedersen; cam kết đa thức |
| 9 | Sigma protocol; Fiat-Shamir transform; inner-product argument | giao thức Sigma; phép biến đổi Fiat-Shamir; lập luận tích trong |
| 10 | dual of a Euclidean lattice; shortest vector problem; closest vector problem | đối ngẫu của một dàn Euclid; bài toán vectơ ngắn nhất; bài toán vectơ gần nhất |
| 10 | bounded distance decoding problem; LLL algorithm; nearest plane algorithm | bài toán giải mã khoảng cách bị chặn; thuật toán LLL; thuật toán mặt phẳng gần nhất |
| 10 | short integer solution problem; learning with errors; leftover hash lemma | bài toán nghiệm nguyên ngắn; học với lỗi; bổ đề băm phần dư |
| 10 | Regev cryptosystem; discrete Gaussian distribution; smoothing parameter | hệ mã hóa Regev; phân phối Gauss rời rạc; tham số làm trơn |
| 10 | worst-case to average-case reduction | phép quy dẫn từ trường hợp xấu nhất về trường hợp trung bình |
| 11 | post-quantum cryptography; module learning with errors | mật mã hậu lượng tử; học với lỗi trên môđun |
| 11 | number-theoretic transform; Fujisaki-Okamoto transform | biến đổi lý thuyết số; phép biến đổi Fujisaki-Okamoto |
| 11 | Fiat-Shamir with aborts; few-time signature; hybrid key exchange | Fiat-Shamir có hủy; chữ ký dùng vài lần; trao đổi khóa lai |
| 5 | conforming oracle; conforming (ciphertext) | máy tiên tri hợp khuôn; hợp khuôn |
| 5 | well formed block; narrowing (step); window of values | khối đúng khuôn dạng; (bước) thu hẹp; cửa sổ |
| 5 | Bleichenbacher's attack; constant-time rejection | tấn công của Bleichenbacher; từ chối trong thời gian hằng số |

### 5.49 Proof Theory (F13)

These words were decided from the plan (docs/plan/86_f13.md) and compared with the registry and with the Vietnamese pages of F2, F3, F5 and F7. They hold for the whole volume. The words of F2, F3, F5 and F7 stay: phép suy dẫn (derivation), nhân chứng (witness), dãy suy diễn (sequent), quy tắc cắt (cut rule), khử cắt (cut elimination), điều kiện biến riêng (eigenvariable condition), phép dịch âm (negative translation), hàm đệ quy nguyên thủy (primitive recursive function), tính phi mâu thuẫn (consistency) and phi vị từ (impredicative). When a chapter makes a word a registry concept, the registry term rules. The title of the volume is Lý thuyết chứng minh.

These words have no firm source and wait for a native reader (#2560): finitary, cut rank, midsequent, realizability, modified realizability, free cut, witnessing method, smash function, comprehension, predicativity, accessible part, collapsing function, norm of a notation and boundedness theorem. The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| proof (as an object); derivation | chứng minh; phép suy dẫn |
| finitary; finitary proof | hữu hạn luận; chứng minh hữu hạn luận. Hữu hạn alone means finite |
| real statement; ideal statement (Hilbert) | mệnh đề thực; mệnh đề lý tưởng |
| height of a derivation; rank of a cut | chiều cao của phép suy dẫn; hạng của phép cắt |
| witness; witnessing term | nhân chứng; hạng thức làm nhân chứng |
| ordinal notation; code for an ordinal | hệ ký hiệu số thứ tự; mã của số thứ tự |
| provable; provably total | chứng minh được; toàn phần một cách chứng minh được |
| reflection (of a theory) | phản xạ. Nguyên lý phản chiếu is the principle of F3 on the levels of the universe |
| schema | lược đồ in arithmetic. F3 has sơ đồ tiên đề thay thế |
| comprehension | nội hàm: tiên đề nội hàm số học. Bao hàm is inclusion |
| colouring; homogeneous set | phép tô màu; tập thuần nhất |
| battle of Hercules and the hydra; head | trận đấu giữa Hercules và con hydra; đầu |
| fragment of arithmetic | mảnh của số học |
| predicative; impredicative | vị từ; phi vị từ, as in F7 |
| ordinal analysis | phân tích bằng số thứ tự |
| collapse (of ordinals) | phép thu gọn. Phép co is the Mostowski collapse of F3 |
| base theory | lý thuyết nền |
| bound (noun) | cận; bị chặn is the adjective |
| arithmetization; code | phép số học hóa; mã |
| Rosser proof; disturbed (of a proof) | chứng minh Rosser; bị phá |
| interpretation of a theory; to restrict quantifiers to a domain | phép diễn giải; giới hạn các lượng từ vào miền |
| detour | đường vòng |
| tactic; inductive family (computer proofs) | chiến thuật; họ quy nạp |
| the planned volume F20 | cuốn sách dự kiến F20 |
| main formula; side formulas or context; minor formula | công thức chính; ngữ cảnh; công thức phụ |
| valid together (of the literals of an axiom) | cùng nhau hằng đúng |
| weakening; inversion | phép làm yếu; phép nghịch đảo |
| instance (of a rule, of a formula) | trường hợp riêng |
| Herbrand disjunction; interpolant | tuyển Herbrand; công thức nội suy |
| prenex; prefix | dạng tiền tố; tiền tố |
| tower of twos; tower of exponentials | tháp gồm các số 2; tháp lũy thừa |
| limit code; walk (along fundamental sequences) | mã giới hạn; đường đi |
| move, play (of a game on codes) | nước đi, ván chơi |
| partner (in the comparison of two trees) | đỉnh tương ứng |
| descent principle; progressive (of a predicate) | nguyên lý giảm; lũy tiến |
| computable in the limit; computable well-order | tính được theo giới hạn; thứ tự tốt tính được |
| tooth, comb (of infinitely many premises in a picture) | răng, cái lược |
| value form; place of a code (in a tower) | dạng giá trị; chỗ |
| repetition rule; name of a derivation; stuck | phép lặp; tên của phép suy dẫn; bị kẹt |
| budget (of a sequence of codes); dominate (of functions); sum law | hạn mức; trội hơn; luật tổng |
| slow-growing hierarchy; to diagonalize over a list | hệ thống phân cấp tăng chậm; lấy đường chéo của một danh sách |
| false path | đường đi qua các công thức sai, in short "đường đi sai" |
| code number; first difference (of two codes); stage of a battle; to cut a head | mã số; chỗ sai khác đầu tiên (của hai mã), in the plural các chỗ sai khác; giai đoạn của trận đấu; chặt một đầu |
| hereditary base; hereditary representation; copy of a branch | cơ số di truyền; biểu diễn di truyền; bản sao của một nhánh |
| realizer; modified realizer; recursor (for a type) | vật hiện thực hóa; vật hiện thực hóa cải biên; hàm đệ quy nguyên thủy $R_\sigma$, always with its letter |
| witness; challenge; to attack, to survive, to fail at | nhân chứng; thách thức; tấn công, đứng vững trước, thất bại tại |
| level of a type; bar recursion; metastability; proof mining | bậc của một kiểu; đệ quy thanh; tính giả ổn định; khai thác chứng minh |
| disjunction property; existence property; thesis of Church; open assumption | tính chất tuyển; tính chất tồn tại; luận đề Church; giả thiết mở |
| intensional; weakly extensional (theory) | có tính nội hàm; có tính ngoại diên yếu. The scheme of comprehension stays tiên đề nội hàm |
| bounded quantifier, unbounded quantifier; alternating quantifiers | lượng từ bị chặn, lượng từ không bị chặn; các lượng từ luân phiên nhau |
| the cut stays (it is not free); every other cut goes away | phép cắt ở lại; mọi phép cắt khác đều khử được |
| truth formula; a formula defines a function in a theory | công thức chân lý; công thức định nghĩa một hàm trong một lý thuyết |
| pigeonhole principle; remainder; common divisor | nguyên lý Dirichlet; số dư; ước chung |
| length of a number; zeros in front | độ dài của một số; các chữ số 0 ở đầu |
| basic function; to cut off a value, cut-off | hàm cơ sở; cắt giá trị, phép cắt giá trị (khác với phép cắt của phép suy dẫn) |
| base theory; ordinary induction | lý thuyết nền; quy nạp thông thường |
| polynomial hierarchy; the hierarchy collapses; oracle | hệ phân cấp đa thức; hệ phân cấp sụp đổ; lời sấm |
| extended resolution; extended Frege system | phép hợp giải mở rộng; hệ Frege mở rộng |
| integer square root; carry | căn bậc hai nguyên; số nhớ |
| rising sequence (never falls); bounded rising sequence | dãy không giảm; dãy không giảm bị chặn trên |
| true numbers; strange numbers (of a model) | số chuẩn; số không chuẩn |
| tree of zeros and ones; dead end; just outside the tree | cây 0-1; ngõ cụt; ngay bên ngoài cây |
| gap (between two thirds of an interval) | khe hở |
| equivalent over RCA₀ | tương đương trên RCA₀ |
| arithmetical transfinite recursion | đệ quy siêu hạn số học |
| divisible part of a group | phần chia được của một nhóm |
| level (of a set, in ramified analysis); true number; to reach, reachable (Chapter 11) | tầng; số đúng; đạt tới, đạt tới được |
| predicatively provable; autonomy; thesis | chứng minh được một cách vị từ; tính tự trị; luận đề |
| bad sequence; to embed in, embeddable (words, trees); node | dãy xấu; nhúng vào, nhúng được vào; nút |
| monotone operator; stage (of an element, of an inductive definition) | toán tử đơn điệu; giai đoạn |
| ordinal notation (Chapter 12); recipe; built | ký hiệu số thứ tự, always in full; cách dựng; dựng được |
| to collapse; controlled by an operator | thu gọn; được kiểm soát bởi một toán tử |
| epsilon number; the next epsilon number after x | số epsilon; số epsilon kế tiếp sau x |
| gap embeddability; theorem with gaps | tính nhúng được có khe hở; định lý có khe hở |
| minor (of a graph); to contract an edge | minor; co cạnh |
| universe; W-type; univalence axiom | vũ trụ; kiểu W; tiên đề đơn trị |
| bar induction; well-founded tree | quy nạp thanh; cây bị chặn dưới tốt |
| reduction (of one theory to another) | phép quy về |
| position (in a game); winning strategy | vị trí; chiến lược thắng |
| rumor; round (of a rumor) | tin đồn; vòng |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | Hilbert's program; finitary proof; primitive recursive arithmetic | chương trình Hilbert; chứng minh hữu hạn luận; số học đệ quy nguyên thủy |
| 1 | conservative extension; speed-up of proofs | mở rộng bảo toàn; sự rút ngắn chứng minh |
| 2 | one-sided sequent calculus; negation normal form; cut rank | phép tính dãy suy diễn một phía; dạng chuẩn phủ định; hạng cắt |
| 2 | Herbrand's theorem; Herbrand normal form; Skolemization; midsequent theorem | định lý Herbrand; dạng chuẩn Herbrand; phép Skolem hóa; định lý dãy suy diễn giữa |
| 3 | ordinal notation; natural sum; norm of an ordinal notation | hệ ký hiệu số thứ tự; tổng tự nhiên; chuẩn của một ký hiệu số thứ tự |
| 3 | fundamental sequence; schema of transfinite induction; multiset order | dãy cơ bản; lược đồ quy nạp siêu hạn; thứ tự trên các đa tập |
| 4 | ω-rule; infinitary derivation; boundedness theorem | quy tắc ω; phép suy dẫn vô hạn; định lý về tính bị chặn |
| 4 | proof-theoretic ordinal; Gentzen jump | số thứ tự chứng minh; bước nhảy Gentzen |
| 5 | provably total function; fast-growing hierarchy; Hardy hierarchy | hàm toàn phần chứng minh được; hệ thống phân cấp tăng nhanh; hệ thống phân cấp Hardy |
| 5 | controlled descending sequence; reflection principle for a theory | dãy giảm có kiểm soát; nguyên lý phản xạ của một lý thuyết |
| 6 | independence result; hydra game; relatively large set; Paris-Harrington principle | kết quả độc lập; trò chơi hydra; tập lớn tương đối; nguyên lý Paris-Harrington |
| 7 | Heyting arithmetic; realizability; Friedman translation; Markov's principle | số học Heyting; tính hiện thực hóa được; phép dịch Friedman; nguyên lý Markov |
| 7 | modified realizability; Dialectica interpretation; no-counterexample interpretation | tính hiện thực hóa được cải biên; phép diễn giải Dialectica; phép diễn giải không phản ví dụ |
| 8 | Σₙ induction; least number principle for a class of formulas; collection schema | quy nạp Σₙ; nguyên lý số nhỏ nhất cho một lớp công thức; lược đồ thu thập |
| 8 | free cut; witnessing method | phép cắt tự do; phương pháp nhân chứng |
| 9 | bounded arithmetic; Parikh's theorem; smash function | số học bị chặn; định lý Parikh; hàm thăng |
| 9 | bounded recursion on notation; polynomial induction | đệ quy bị chặn theo ký hiệu; quy nạp đa thức |
| 10 | second-order arithmetic; recursive comprehension; arithmetical comprehension | số học bậc hai; tiên đề nội hàm đệ quy; tiên đề nội hàm số học |
| 10 | ω-model; Turing ideal; weak König's lemma; low set; low basis theorem; reverse mathematics | ω-mô hình; iđêan Turing; bổ đề König yếu; tập bậc thấp; định lý cơ sở bậc thấp; toán học đảo ngược |
| 11 | Veblen function; Γ₀; well-ordering principle for an ordinal function | hàm Veblen; Γ₀; nguyên lý thứ tự tốt cho một hàm số thứ tự |
| 11 | ramified analysis; predicativity; well-quasi-order; Higman's lemma; Kruskal's tree theorem | giải tích phân tầng; tính vị từ; tựa thứ tự tốt; bổ đề Higman; định lý cây Kruskal |
| 12 | inductive definition; theory of one inductive definition; accessible part | định nghĩa quy nạp; lý thuyết một định nghĩa quy nạp; phần đạt tới được |
| 12 | ordinal collapsing function; Bachmann-Howard ordinal; Π¹₁ comprehension | hàm thu gọn số thứ tự; số thứ tự Bachmann-Howard; tiên đề nội hàm Π¹₁ |

Volumes named in the front and back matter: F2 Logic; F3 Lý thuyết tập hợp; F5 Tính toán được; F7 Lý thuyết kiểu; F8 Lý thuyết mô hình; F9 Phương pháp forcing; F16 Bản số lớn và các mô hình trong; F20 Toán học đảo ngược; F22 Khai thác chứng minh; D17 Lý thuyết Ramsey; D24 Độ phức tạp mạch và chứng minh.

### 5.50 Finite Group Theory (A15)

These words were decided from the plan (docs/plan/87_a15.md) and compared with the registry and with the Vietnamese pages of A3, A8 and D5. They hold for the whole volume. The words of A3 and A8 stay: nhóm con chuẩn tắc (normal subgroup), hoán tử (commutator), nhóm con ổn định (stabilizer), tâm hóa tử (centralizer), chuẩn hóa tử (normalizer), phần bù (complement), nhân tử hợp thành (composition factor), tích nửa trực tiếp (semidirect product), tích vòng hoa (wreath product), hạt nhân Frobenius (Frobenius kernel), lớp kép (double coset), phép đối hợp (involution) and thiết kế Witt (Witt design). When a chapter makes a word a registry concept, the registry term rules. The title of the volume is Lý thuyết nhóm hữu hạn.

These words have no firm source and wait for a native reader (#2560): holomorph, layer of a group, quasisimple, almost simple, extraspecial, coclass, focal subgroup, weakly closed, essential subgroup, transvection, diagonal automorphism, twisted wreath product, quasithin and synthematic total. The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| local subgroup; local method | nhóm con địa phương; phương pháp địa phương |
| fusion | fusion, kept as in A8 |
| transfer; transposition | phép chuyển; chuyển vị |
| perfect group; complete group | nhóm hoàn hảo; nhóm đầy đủ |
| centre; central; centralizes | tâm; nằm trong tâm; giao hoán với mọi phần tử của |
| core of a subgroup; p-core | lõi của nhóm con; p-lõi |
| socle | đế |
| layer; component | tầng; thành phần |
| block of a permutation group; block of characters | khối; p-khối, where both can occur |
| primitive; quasiprimitive | nguyên thủy; tựa nguyên thủy |
| 2-transitive; k-transitive; sharply k-transitive | bắc cầu kép or 2-bắc cầu; k-bắc cầu; k-bắc cầu chính xác |
| degree of a permutation group; order | bậc của nhóm hoán vị; cấp |
| shuffle (of cards) | cách tráo; phép tráo bài |
| isotropic; totally isotropic; singular vector | đẳng hướng; hoàn toàn đẳng hướng; vectơ kỳ dị |
| polar form of a quadratic form | dạng cực. Dạng lượng giác is the polar form of a complex number |
| transvection (of a vector space) | phép co dịch. Phép tịnh tiến trắc địa is the transvection of a symmetric space in G8 |
| double cover; covering group | phủ kép; nhóm phủ |
| affine, almost simple, diagonal, product and twisted wreath type | kiểu afin; kiểu hầu đơn; kiểu đường chéo; kiểu tích; kiểu tích vòng hoa xoắn |
| classification (of the finite simple groups) | định lý phân loại for the theorem; sự phân loại for the work |
| claim (a result that has only a preprint) | tuyên bố |
| building; signalizer | building; signalizer, both kept |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | semiregular action; regular action; holomorph | tác động nửa chính quy; tác động chính quy; nhóm toàn hình (holomorph) |
| 1 | block of imprimitivity; block system; primitive permutation group | khối của nhóm hoán vị; hệ khối; nhóm hoán vị nguyên thủy |
| 1 | orbital graph; suborbit | đồ thị quỹ đạo; quỹ đạo con |
| 1 | characteristic subgroup; minimal normal subgroup; socle of a group; elementary abelian group | nhóm con đặc trưng; nhóm con chuẩn tắc tối tiểu; đế của nhóm; nhóm abel sơ cấp |
| 1 | multiply transitive action; sharply k-transitive action; theorem of Jordan on primitive groups | tác động bắc cầu bội; tác động k-bắc cầu chính xác; định lý Jordan về nhóm nguyên thủy |
| 2 | Frattini subgroup; Burnside basis theorem; three subgroups lemma; Thompson subgroup | nhóm con Frattini; định lý cơ sở Burnside; bổ đề ba nhóm con; nhóm con Thompson |
| 2 | generalized quaternion group; semidihedral group; central product | nhóm quaternion suy rộng; nhóm nửa nhị diện; tích tâm |
| 2 | extraspecial group; p-group of maximal class; coclass | nhóm siêu đặc biệt; p-nhóm có lớp cực đại; đối lớp |
| 3 | Schur-Zassenhaus theorem; coprime action; Glauberman's lemma | định lý Schur-Zassenhaus; tác động nguyên tố cùng nhau; bổ đề Glauberman |
| 3 | Hall subgroup; Sylow system; Carter subgroup; chief series; supersolvable group | nhóm con Hall; hệ Sylow; nhóm con Carter; dãy chính; nhóm siêu giải được |
| 4 | transfer homomorphism; normal p-complement; metacyclic group | đồng cấu chuyển; p-phần bù chuẩn tắc; nhóm metacyclic |
| 4 | perfect group; central extension; universal central extension; Schur multiplier | nhóm hoàn hảo; mở rộng tâm; mở rộng tâm phổ dụng; nhân tử Schur |
| 5 | fusion; control of fusion; weakly closed subgroup; focal subgroup | fusion; sự kiểm soát fusion; nhóm con đóng yếu; nhóm con tiêu điểm |
| 5 | two elements are fused in G; the group P controls fusion | hai phần tử fusion với nhau trong G; nhóm P kiểm soát fusion |
| 5 | Alperin's fusion theorem; strongly p-embedded subgroup; essential subgroup | định lý fusion Alperin; nhóm con p-nhúng mạnh; nhóm con cốt yếu |
| 5 | p-local subgroup; p-nilpotent group; fusion system | nhóm con p-địa phương; nhóm p-lũy linh; hệ fusion |
| 5 | exotic fusion system; saturated; fully normalized subgroup; restriction of a map | hệ fusion lạ; bão hòa; nhóm con được chuẩn hóa đầy đủ; thu hẹp của một ánh xạ |
| 6 | theorem of Frobenius and Wielandt; fixed-point-free automorphism; near-field | định lý Frobenius-Wielandt; tự đẳng cấu không có điểm bất động; gần trường |
| 6 | trivial intersection subgroup; exceptional characters; odd order theorem | nhóm con giao tầm thường; các đặc trưng ngoại lệ; định lý cấp lẻ |
| 7 | p-core; Fitting subgroup; subnormal subgroup; solvable radical | p-lõi; nhóm con Fitting; nhóm con á chuẩn tắc; căn giải được |
| 7 | quasisimple group; component of a group; layer of a group; generalized Fitting subgroup | nhóm tựa đơn; thành phần của nhóm; tầng của nhóm; nhóm con Fitting suy rộng |
| 7 | p-solvable group; almost simple group; outer automorphism group | nhóm p-giải được; nhóm hầu đơn; nhóm tự đẳng cấu ngoài |
| 7 | synthematic total; Schreier's conjecture | hệ năm bộ ghép cặp (synthematic total); giả thuyết Schreier |
| 8 | special linear group; projective special linear group; transvection; Iwasawa's lemma | nhóm tuyến tính đặc biệt; nhóm tuyến tính đặc biệt xạ ảnh; phép co dịch (transvection); bổ đề Iwasawa |
| 8 | flag of subspaces; Bruhat decomposition of GLₙ(q); field automorphism; graph automorphism; diagonal automorphism | cờ các không gian con; phân tích Bruhat của GLₙ(q); tự đẳng cấu trường; tự đẳng cấu đồ thị; tự đẳng cấu chéo |
| 9 | finite classical group; finite symplectic group; finite unitary group; finite orthogonal group | nhóm cổ điển hữu hạn; nhóm symplectic hữu hạn; nhóm unita hữu hạn; nhóm trực giao hữu hạn |
| 9 | Witt's extension theorem; symplectic transvection; unitary transvection; polar space; group of Lie type | định lý mở rộng Witt; phép co dịch symplectic; phép co dịch unita; không gian cực; nhóm kiểu Lie |
| 10 | subdirect product of groups; Goursat's lemma; full diagonal subgroup | tích trực tiếp con của các nhóm; bổ đề Goursat; nhóm con chéo đầy đủ |
| 10 | primitive group of diagonal type; product action; twisted wreath product | nhóm nguyên thủy kiểu đường chéo; tác động tích; tích vòng hoa xoắn |
| 10 | O'Nan-Scott theorem; quasiprimitive group | định lý O'Nan-Scott; nhóm tựa nguyên thủy |
| 11 | classification of the finite simple groups; sporadic group; transitive extension; Mathieu group | định lý phân loại các nhóm đơn hữu hạn; nhóm sporadic; mở rộng bắc cầu; nhóm Mathieu |
| 11 | theorem of Brauer and Fowler; centralizer of an involution | định lý Brauer-Fowler; tâm hóa tử của một phép đối hợp |
| 11 | group of component type; group of characteristic 2 type; quasithin group | nhóm kiểu thành phần; nhóm kiểu đặc số 2; nhóm tựa mảnh |

Volumes named in the front and back matter: A1 Đại số tuyến tính; A2 Đại số tuyến tính nâng cao; A3 Nhóm; A4 Vành; A6 Môđun; A8 Biểu diễn của nhóm hữu hạn; A10 Đại số đồng điều; A11 Nhóm đại số; A24 Lý thuyết nhóm tiệm cận; A26 Biểu diễn của nhóm hữu hạn kiểu Lie; D5 Lý thuyết mã; F1 Chứng minh; G19 Đối đồng điều étale; G25 Hình học liên thuộc và building; X15 Đại số đỉnh và Moonshine.

### 5.51 Several complex variables (N15)

These words were decided from the plan (docs/plan/88_n15.md) and compared with the registry and with the Vietnamese pages of N5, N7, N9, N12, G4, G6, G7, G13, A7 and A10. They hold for the whole volume. The words of those volumes stay: hàm chỉnh hình (holomorphic function), hàm phân hình (meromorphic function), ánh xạ song chỉnh hình (biholomorphic map), hàm điều hòa dưới (subharmonic function), toán tử Dolbeault (Dolbeault operator), dạng kiểu (1, 0) (form of type (1, 0)), hàm vét cạn (exhaustion function), hàm làm trơn (mollifier), bó (sheaf), mầm (germ), bó mạch lạc (coherent sheaf), bó iđêan (sheaf of ideals), phủ rẽ nhánh (branched covering), giải thức (resolution), môđun syzygy (syzygy module) and biệt thức (discriminant). When a chapter makes a word a registry concept, the registry term rules. The title of the volume is Hàm nhiều biến phức.

These words have no firm source and wait for a native reader (#2560): polydisc, distinguished boundary, domain of holomorphy, domain of existence, circular domain, tube domain, plurisubharmonic, pseudoconvex, analytic polyhedron, Runge pair, CR function, tangential Cauchy-Riemann equations, multiplier ideal, peak function and least solution. The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| disc; ball; polydisc | đĩa; hình cầu; đa đĩa |
| distinguished boundary; torus of a polydisc | biên đặc biệt; hình xuyến của đa đĩa |
| complex torus | xuyến phức, as in N5 |
| domain; open set | miền (connected and not empty); tập mở |
| domain of holomorphy; domain of existence | miền chỉnh hình; miền tồn tại của một hàm |
| to extend; extension; extension theorem | thác triển, sự thác triển, định lý thác triển, as in N5 and N13. Mở rộng is the extension of a field or of a group |
| hull (holomorphic, polynomial, plurisubharmonic) | bao, as in bao lồi: bao lồi chỉnh hình, bao đa thức, bao đa điều hòa dưới |
| plurisubharmonic; pluriharmonic | đa điều hòa dưới; đa điều hòa. Hàm song điều hòa is the biharmonic function of N9 |
| pseudoconvex; strongly pseudoconvex | giả lồi; giả lồi mạnh |
| defining function of a boundary | hàm xác định của biên |
| shell; annulus | vỏ cầu; hình vành khăn |
| weight | trọng: không gian L² với trọng e^{-φ}. Trọng số is the weight of an edge or of a sum |
| least solution (of the ∂̄-equation) | nghiệm có chuẩn nhỏ nhất |
| kernel (Bergman); kernel (of a map) | nhân Bergman, as nhân Poisson; hạt nhân. The space with a reproducing kernel of C5 has hạch tái sinh, and the text of 11.2 names both words once |
| cut-off function; peak function | hàm cắt; hàm đỉnh |
| ring of germs; order of a germ; germ regular in z_n | vành các mầm; cấp của mầm; mầm chính quy theo z_n |
| preparation theorem; division theorem | định lý chuẩn bị; định lý chia |
| unit; factorial ring; Noetherian ring | phần tử khả nghịch; miền phân tích duy nhất; vành Noether, as in A4 and A7 |
| analytic set | tập giải tích phức at the definition, then tập giải tích. The analytic set of F9 is tập giải tích of descriptive set theory, and the text says so once |
| irreducible; irreducible component | bất khả quy; thành phần bất khả quy |
| number of sheets | số tờ của phủ |
| zero set; pole; order of a zero | tập không điểm; cực điểm; cấp của không điểm |
| finite map; proper map; fiber | ánh xạ hữu hạn; ánh xạ riêng; thớ |
| sheaf of relations; of finite type | bó các quan hệ; kiểu hữu hạn |
| global section; stalk | lát cắt toàn cục; thớ của bó, as in F6 |
| box; slab | hộp; lát |
| Stein manifold; principle of Oka | đa tạp Stein; nguyên lý Oka |
| hypersurface; complex tangent space | siêu mặt; không gian tiếp xúc phức |
| moment (of a function on a circle) | mômen |
| slice (of a domain) | lát cắt của miền. A section of a sheaf is lát cắt too, so a sentence that has both writes miền con Ω_t for the slice |
| logarithmic capacity | dung lượng lôgarit. Dung tích is the word of S7 for vessels |
| sharp (constant) | tốt nhất: hằng số tốt nhất |
| the planned volumes G15, G29 and N50 | các cuốn sách dự kiến G15, G29 và N50 |
| bidisc; radii of a polydisc | song đĩa (bidisc at its first use); bộ bán kính |
| slice; model domain; shear; iterate of a map | lát cắt; miền mẫu; phép trượt; ánh xạ lặp (giá trị lặp for the values) |
| basis form; ∂̄-closed; zero of order m | dạng cơ sở; ∂̄-đóng; không điểm cấp m |
| Cauchy's estimates; maximum principle | ước lượng Cauchy, as in N5; nguyên lý cực đại |
| good polydisc; order of a germ; monodromy | đa đĩa tốt; cấp của mầm; đơn đạo |
| convex polygonal line; truncated series; initial part | đường gấp khúc lồi; chuỗi cắt cụt; phần đầu |
| spherical shell; compact support; gluing of two solutions | vỏ cầu; giá compact; dán hai nghiệm |
| cusp of a curve; corner at a cusp; sheet over the base | điểm lùi của đường cong; mũi nhọn; tờ |
| cone; discriminant; proper map | nón; biệt thức; ánh xạ riêng |
| compact exhaustion; affine function; spherical shell; slit disc; chronicle | phép vét cạn bằng các bao; hàm afin; vỏ cầu; đĩa bị rạch; bài biên niên sử |
| exhaustion function (of a domain); weakly pseudoconvex point; worm domain | hàm vét cạn; điểm giả lồi yếu; miền hình con sâu |
| continuous family of discs; signed distance to the boundary | họ liên tục các đĩa; khoảng cách có dấu đến biên |
| direct image of a sheaf; support and annihilator of a coherent sheaf; Koszul complex | ảnh trực tiếp của bó; giá và linh hóa tử của bó mạch lạc; phức Koszul |
| diagonal sequence; power iteration; cross term, curvature term | dãy đường chéo; phép lặp lũy thừa; số hạng hỗn hợp, số hạng độ cong |
| colimit; derived limit; flasque sheaf | đối giới hạn; giới hạn dẫn xuất; bó nhão |
| slice (of a set or a box); obstruction | mặt cắt; trở ngại |
| Oka manifold; contractible space | đa tạp Oka; không gian co rút được |
| transformation rule (of the Bergman kernel); invariant metric | quy tắc biến đổi; mêtric bất biến |
| complete orthonormal system | hệ trực chuẩn đầy đủ |
| punctured disc; best constant; strong openness property | đĩa thủng; hằng số tốt nhất; tính mở mạnh |
| overlap (of two sets of a cover); cocycle; pullback of a form | phần giao; đối chu trình; phép kéo lùi |
| winding number; solvable with continuous functions; symbol of an operator | số vòng quay; giải được bằng các hàm liên tục; biểu trưng của toán tử |
| pole of a weight (a point where it is −∞) | cực điểm của trọng, the same word as for a function |
| Lebesgue's covering lemma; Lagrange's identity; weighted least squares | bổ đề phủ Lebesgue; đồng nhất thức Lagrange; bình phương tối thiểu có trọng số |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | polydisc; distinguished boundary; circular domain | đa đĩa; biên đặc biệt; miền tròn |
| 1 | holomorphic function of several variables; biholomorphic domains | hàm chỉnh hình nhiều biến; các miền song chỉnh hình với nhau |
| 1 | form of type (p, q); ∂̄-equation; Cartan's uniqueness theorem | dạng kiểu (p, q); phương trình ∂̄; định lý duy nhất Cartan |
| 2 | Hartogs figure; Hartogs' extension theorem | hình Hartogs; định lý thác triển Hartogs |
| 2 | Reinhardt domain; logarithmically convex Reinhardt domain | miền Reinhardt; miền Reinhardt lồi lôgarit |
| 2 | Cauchy transform of a function on the plane; Cauchy-Pompeiu formula; Dolbeault-Grothendieck lemma | biến đổi Cauchy của hàm trên mặt phẳng; công thức Cauchy-Pompeiu; bổ đề Dolbeault-Grothendieck |
| 3 | domain of holomorphy; domain of existence; Hartogs triangle | miền chỉnh hình; miền tồn tại; tam giác Hartogs |
| 3 | holomorphically convex hull; holomorphically convex domain; polynomially convex set | bao lồi chỉnh hình; miền lồi chỉnh hình; tập lồi đa thức |
| 3 | Cartan-Thullen theorem; analytic polyhedron | định lý Cartan-Thullen; khối đa diện giải tích |
| 4 | plurisubharmonic function; plurisubharmonic hull; Levi form | hàm đa điều hòa dưới; bao đa điều hòa dưới; dạng Levi |
| 4 | pseudoconvex domain; strongly pseudoconvex domain; continuity principle for discs | miền giả lồi; miền giả lồi mạnh; nguyên lý liên tục cho các đĩa |
| 4 | tube domain; Hartogs domain of a function; defining function of a boundary | miền ống; miền Hartogs của một hàm; hàm xác định của biên |
| 4 | Hartogs' theorem on separate analyticity | định lý Hartogs về tính giải tích theo từng biến |
| 5 | weighted L² space of forms; Hörmander's L² theorem | không gian L² có trọng của các dạng; định lý L² của Hörmander |
| 5 | Friedrichs' lemma on commutators; basic identity for the ∂̄-complex; minimal solution of the ∂̄-equation | bổ đề Friedrichs về hoán tử; đồng nhất thức cơ bản cho phức ∂̄; nghiệm có chuẩn nhỏ nhất của phương trình ∂̄ |
| 6 | Levi problem; Behnke-Stein theorem on unions | bài toán Levi; định lý Behnke-Stein về hợp tăng |
| 6 | Runge pair of domains; Oka-Weil theorem | cặp miền Runge; định lý Oka-Weil |
| 6 | first Cousin problem; second Cousin problem | bài toán Cousin thứ nhất; bài toán Cousin thứ hai |
| 7 | ring of germs of holomorphic functions; germ regular in a variable | vành các mầm hàm chỉnh hình; mầm chính quy theo một biến |
| 7 | Weierstrass polynomial; Weierstrass preparation theorem; Weierstrass division for germs; Puiseux series | đa thức Weierstrass; định lý chuẩn bị Weierstrass; phép chia Weierstrass cho mầm; chuỗi Puiseux |
| 8 | complex analytic set; irreducible germ of an analytic set; regular point of an analytic set | tập giải tích phức; mầm bất khả quy của tập giải tích; điểm chính quy của tập giải tích |
| 8 | local parametrization theorem; dimension of an analytic set; finite holomorphic map | định lý tham số hóa địa phương; số chiều của tập giải tích; ánh xạ chỉnh hình hữu hạn |
| 8 | Rückert's Nullstellensatz; Chow's theorem on analytic sets | định lý không điểm Rückert; định lý Chow về tập giải tích |
| 9 | coherent analytic sheaf; sheaf of relations; ideal sheaf of an analytic set; complex space | bó giải tích mạch lạc; bó các quan hệ; bó iđêan của tập giải tích; không gian phức |
| 9 | Oka's coherence theorem; Cartan's coherence theorem | định lý mạch lạc Oka; định lý mạch lạc Cartan |
| 10 | complex manifold; Stein manifold; Dolbeault cohomology | đa tạp phức; đa tạp Stein; đối đồng điều Dolbeault |
| 10 | Cartan's theorem A; Cartan's theorem B; Cartan's lemma on holomorphic matrices; Oka principle | định lý A của Cartan; định lý B của Cartan; bổ đề Cartan về ma trận chỉnh hình; nguyên lý Oka |
| 11 | Bergman space; Bergman kernel; Bergman metric; Bergman projection | không gian Bergman; nhân Bergman; mêtric Bergman; phép chiếu Bergman |
| 11 | real hypersurface with its CR structure; CR function; tangential Cauchy-Riemann equations; Lewy's extension theorem | siêu mặt thực với cấu trúc CR; hàm CR; phương trình Cauchy-Riemann tiếp xúc; định lý thác triển Lewy |
| 12 | Ohsawa-Takegoshi theorem; logarithmic capacity with respect to a point; Suita conjecture | định lý Ohsawa-Takegoshi; dung lượng lôgarit đối với một điểm; giả thuyết Suita |
| 12 | Lelong number; multiplier ideal sheaf; Demailly's approximation; Siu's semicontinuity theorem | số Lelong; bó iđêan nhân tử; xấp xỉ Demailly; định lý nửa liên tục Siu |

Volumes named in the front and back matter: the titles of N5, N7, N9, N20, G4, G6, G13, A7 and A10 are those of their Vietnamese pages. G14, G15, G29 and N50 are planned volumes: G14 Đối đồng điều của lược đồ; G15 Hình học phức; G29 Kỳ dị; N50 Lý thuyết đa thế vị và phương trình Monge-Ampère phức.

### 5.52 Cohomology of schemes (G14)

These words were decided from the plan (docs/plan/89_g14.md) and compared with the registry and with the Vietnamese pages of G13, A10, A7, G7 and G6. They hold for the whole volume. The words of those volumes stay: lược đồ (scheme), bó mạch lạc (coherent sheaf), bó tựa mạch lạc (quasi-coherent sheaf), bó khả nghịch (invertible sheaf), bó xoắn Serre (twisting sheaf), bó khả nghịch dồi dào (ample invertible sheaf), bó đối pháp (conormal sheaf), cấu xạ phẳng (flat morphism), phép nổ (blow-up), ước ngoại lệ (exceptional divisor), đối đồng điều của bó (sheaf cohomology), bó nhão (flasque sheaf), dịch chuyển số chiều (dimension shifting), dãy phổ (spectral sequence), giống (genus), thặng dư (residue) and lớp cản trở (obstruction class). When a chapter makes a word a registry concept, the registry term rules. The title of the volume is Đối đồng điều của lược đồ.

These words have no firm source and wait for a native reader (#2560): dévissage, regularity in the sense of Castelnuovo and Mumford, dualizing sheaf, splitting type, seesaw theorem, semicontinuity, theorem on formal functions, Snapper polynomial, Gotzmann number, irregularity of a surface, liftable scheme, rational equivalence, fundamental cycle, deformation to the normal cone and Gysin homomorphism. The first use of each in the volume has the English word in brackets.

Words that need a choice:

| English | Vietnamese |
|---|---|
| cohomology; cohomology group in degree i | đối đồng điều; nhóm đối đồng điều bậc i |
| stalk; fiber of a morphism; fiber of a sheaf at a point | thớ của bó; thớ; thớ thặng dư, as in G13 |
| section; global section; generated by its sections | lát cắt; lát cắt toàn cục; sinh bởi các lát cắt toàn cục |
| extension by zero; extension of sheaves; to extend a section | thác triển bởi 0; mở rộng; thác triển |
| cover; affine cover; refinement of a cover | phủ; phủ afin; phép làm mịn của phủ |
| cochain; alternating cochain; cocycle; coboundary | đối xích; đối xích thay phiên; đối chu trình; đối bờ, as in A10 |
| algebraic cycle; zero-cycle | chu trình đại số; 0-chu trình. Đối chu trình is the cocycle, and chu trình of D3 is a cycle in a graph |
| torsor; trivial torsor | torsor, not translated, explained at the first use; torsor tầm thường |
| twist; twisted sheaf; torsion sheaf | phép xoắn; bó được xoắn; bó xoắn theo nghĩa môđun. The two meanings of xoắn never stand in one sentence without a noun |
| direct image; higher direct image; pullback | ảnh trực tiếp; ảnh trực tiếp bậc cao; kéo lùi |
| base change; flat base change | phép đổi cơ sở; phép đổi cơ sở phẳng, as in G13 |
| perfect pairing; duality; dual sheaf; dualizing sheaf | ghép cặp hoàn hảo; đối ngẫu; bó đối ngẫu; bó đối ngẫu hóa |
| trace map; residue | ánh xạ vết; thặng dư |
| regular sequence; depth; local complete intersection | dãy chính quy; độ sâu; giao đầy đủ địa phương |
| regular (local ring); m-regular (sheaf); regularity | chính quy; m-chính quy; chỉ số chính quy |
| arithmetic genus; geometric genus; irregularity | giống số học; giống hình học; độ bất thường |
| degree (of a line bundle, of a zero-cycle, of a variety) | bậc |
| node; cusp; nodal curve; tacnode | điểm nút; điểm lùi; đường cong có điểm nút; điểm tự tiếp xúc, as in G7 |
| wild ramification; tame ramification | phân nhánh hoang dã; phân nhánh hiền, as in T5 |
| ramification divisor; different | ước phân nhánh; iđêan sai phân |
| special divisor; canonical curve | ước đặc biệt; đường cong chính tắc, as in G7 |
| intersection number; self-intersection number | số giao; số tự giao, as in G7 |
| numerically trivial; numerical equivalence | tầm thường về số; tương đương số |
| signature; index theorem | ký số; định lý chỉ số |
| surface; ruled surface; geometrically ruled surface | mặt; mặt kẻ; mặt kẻ hình học. In G3 a ruled surface is made of lines in ℝ³ |
| flat family; special fiber; general fiber | họ phẳng; thớ đặc biệt; thớ tổng quát |
| upper semicontinuous; to jump | nửa liên tục trên; nhảy |
| formal completion; formal function | đầy đủ hóa hình thức; hàm hình thức |
| deformation of first order; to lift; lifting | biến dạng cấp một; nâng; phép nâng |
| closed form; exact form (differentials) | dạng đóng; dạng khớp |
| degenerate (spectral sequence); degeneration (of a family) | suy biến; sự suy biến. The first use says which one |
| perfect field; Frobenius; relative Frobenius | trường hoàn chỉnh; Frobenius; Frobenius tương đối |
| rationally equivalent to zero | tương đương hữu tỉ với 0 |
| push-forward; pull-back (of cycles) | đẩy tới; kéo lùi |
| normal cone; normal sheaf; normal bundle | nón pháp tuyến; bó pháp; phân thớ pháp |
| excess intersection; proper intersection | giao dư; giao đúng số chiều |
| milestone; stated without proof | cột mốc; chỉ phát biểu |
| Godement resolution; flasque resolution | giải thức Godement; giải thức nhão |
| lift of a section; torsor of lifts | lát cắt nâng; torsor các lát cắt nâng |
| thickening (closed subscheme with a nilpotent ideal) | phép làm dày |
| layer of a filtration of a sheaf | tầng |
| nine lemma (three by three diagram) | bổ đề chín |
| leading vector (of a row); second difference; punctured spectrum | vectơ hệ số đầu; sai phân cấp hai; phổ thủng |
| gap (a section that no form gives); skew lines; punctured cone; evaluation map | khoảng hở; đường thẳng chéo nhau; nón thủng; ánh xạ lấy giá trị |
| Taylor resolution | giải thức Taylor |
| triangulated space; triangulation | không gian được tam giác phân; phép tam giác phân |
| linkage; C is linked to D by X | sự liên kết; C liên kết với D qua X |
| commutator | giao hoán tử |
| local duality | đối ngẫu địa phương |
| gap at a point (a pole order that no function has); weight of a point | khoảng trống, as in G6, while khoảng hở is the gap of Chapter 3; trọng số |
| index of speciality; exponent of the different | chỉ số đặc biệt; số mũ của iđêan sai phân |
| pencil; double pole; pole order | chùm; cực điểm kép; cấp cực điểm |
| slope; semistable; saturation of a subsheaf | độ dốc; nửa ổn định; sự bão hòa |
| base change map; to commute with base change; test at one point | ánh xạ đổi cơ sở; giao hoán với phép đổi cơ sở; kiểm tra tại một điểm |
| rigid; trivial deformation; to vary, to move | cứng; biến dạng tầm thường; thay đổi, chuyển động |
| block of a matrix; error term (of a limit) | khối; số hạng sai số |
| scheme-theoretic image; contraction of a connected component | ảnh theo nghĩa lược đồ; co mỗi thành phần liên thông về một điểm |
| intersection pairing; ample cone; double six | phép ghép cặp giao; nón dồi dào; bộ sáu kép |
| to move a curve; to be rigid (a curve) | di chuyển một đường cong; là cứng |
| birational onto its image | song hữu tỉ lên ảnh của nó |
| shift of degrees; chain of submodules; chain of three lines | phép dịch bậc; xích; chuỗi ba đường thẳng |
| base (of a family); basis; rational quartic | cơ sở (của một họ); cơ sở; đường cong hữu tỉ bậc bốn |
| numerical test; package test (Go) | tiêu chuẩn số; phần kiểm thử của gói |
| twist of a scheme by Frobenius; lift of Frobenius; to shrink an open set | lược đồ xoắn; phép nâng Frobenius; thu nhỏ |
| splitting (of an extension or a complex); to split | phép chẻ; chẻ ra |
| supersingular; Hasse invariant; Hochschild homology | siêu kỳ dị; hệ số Hasse; đồng điều Hochschild |
| spreading out; model over a ring | phép trải rộng; mô hình |
| excision; affine bundle; external product | phép cắt bỏ; phân thớ afin; tích ngoài |
| lattice; uniformizer; factorial domain | dàn; phần tử đơn trị hóa; miền phân tích duy nhất |
| flat of a relative dimension; of pure dimension k | phẳng và có số chiều tương đối không đổi; có số chiều thuần k |
| strict transform; lowest form; not identically zero | biến đổi ngặt; dạng bậc thấp nhất; không đồng nhất bằng 0 |
| normal sheaf; normal cone; deformation space | bó pháp; nón pháp tuyến; không gian biến dạng |
| splitting principle; Chern roots | nguyên lý chẻ; nghiệm Chern |
| total Chern class; top Chern class; Chern character; Todd class | lớp Chern toàn phần; lớp Chern cao nhất; đặc trưng Chern; lớp Todd |
| specialization (of a class); lift of a class; self-intersection formula | phép đặc biệt hóa; lớp nâng; công thức tự giao |
| total space of a bundle; space of lines; universal subbundle | không gian toàn phần; không gian các đường thẳng; phân thớ con phổ dụng |
| scheme of zeros; chart of a variety | lược đồ không điểm; mảnh, while a chart of a manifold is bản đồ |
| quintic threefold; complex multiplication; dual plane | đa tạp ba chiều bậc năm; phép nhân phức; mặt phẳng đối ngẫu |

Terms that the plan homes, by chapter. The short words đường cong siêu eliptic, đường cong chính tắc and số tự giao are forms of concepts of G6 and G7, so three terms below are longer. The text may write the short word after the first use.

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | extension by zero; injective sheaf of modules; sheaf of discontinuous sections | thác triển bởi 0; bó môđun nội xạ; bó các lát cắt không liên tục |
| 1 | Grothendieck's vanishing theorem; torsor under a sheaf of groups; higher direct image | định lý triệt tiêu Grothendieck; torsor dưới một bó nhóm; ảnh trực tiếp bậc cao |
| 2 | Čech cohomology; alternating cochain; Čech complex of an affine cover | đối đồng điều Čech; đối xích thay phiên; phức Čech của một phủ afin |
| 2 | Serre's criterion for affine schemes; flat base change; cup product in sheaf cohomology | tiêu chuẩn Serre cho lược đồ afin; phép đổi cơ sở phẳng; tích cup trong đối đồng điều của bó |
| 3 | cohomology of projective space; trace map; projective complete intersection scheme | đối đồng điều của không gian xạ ảnh; ánh xạ vết; lược đồ giao đầy đủ xạ ảnh |
| 3 | Bott's formula; splitting type; Horrocks' criterion | công thức Bott; kiểu phân rã; tiêu chuẩn Horrocks |
| 4 | Serre's finiteness theorem; Serre's vanishing theorem; projectively normal | định lý hữu hạn Serre; định lý triệt tiêu Serre; chuẩn tắc xạ ảnh |
| 4 | dévissage of coherent sheaves; Euler characteristic of a coherent sheaf | phép tháo gỡ bó mạch lạc; đặc trưng Euler của bó mạch lạc |
| 4 | arithmetic genus; Castelnuovo-Mumford regularity | giống số học; chỉ số chính quy Castelnuovo-Mumford |
| 5 | Ext sheaf; local-to-global spectral sequence for Ext; dualizing sheaf | bó Ext; dãy phổ từ địa phương đến toàn cục cho Ext; bó đối ngẫu hóa |
| 5 | Cohen-Macaulay scheme; Serre duality for projective schemes; lemma of Enriques, Severi and Zariski | lược đồ Cohen-Macaulay; đối ngẫu Serre cho lược đồ xạ ảnh; bổ đề Enriques-Severi-Zariski |
| 5 | local complete intersection; trace of differentials; Grothendieck duality | giao đầy đủ địa phương; vết của vi phân; đối ngẫu Grothendieck |
| 6 | degree of an invertible sheaf on a curve; degree of a vector bundle; Riemann-Roch theorem for sheaves on a curve | bậc của bó khả nghịch trên đường cong; bậc của phân thớ vectơ; định lý Riemann-Roch cho bó trên đường cong |
| 6 | nodal curve; ramification divisor of a separable map; wild ramification; Artin-Schreier curve | đường cong có điểm nút; ước phân nhánh của ánh xạ tách được; phân nhánh hoang dã; đường cong Artin-Schreier |
| 6 | special divisor; Clifford's theorem for curves over a field; hyperelliptic curve over a field | ước đặc biệt; định lý Clifford cho đường cong trên một trường; đường cong siêu eliptic trên một trường |
| 6 | canonical curve in projective space; Petri's theorem | đường cong chính tắc trong không gian xạ ảnh; định lý Petri |
| 6 | short forms: degree of an invertible sheaf; Riemann-Roch theorem for sheaves; Clifford's theorem for curves | bậc của bó khả nghịch; định lý Riemann-Roch cho bó; định lý Clifford cho đường cong |
| 7 | intersection number on a surface; self-intersection number on a surface; Riemann-Roch theorem for surfaces | số giao trên mặt; số tự giao của một ước trên mặt; định lý Riemann-Roch cho mặt |
| 7 | irregularity; geometric genus of a surface; numerical equivalence; Néron-Severi group | độ bất thường; giống hình học của mặt; tương đương số; nhóm Néron-Severi |
| 7 | Hodge index theorem; Nakai-Moishezon criterion; Castelnuovo-Severi inequality | định lý chỉ số Hodge; tiêu chuẩn Nakai-Moishezon; bất đẳng thức Castelnuovo-Severi |
| 7 | Weil bound for curves; geometrically ruled surface; Noether's formula | cận Weil cho đường cong; mặt kẻ hình học; công thức Noether |
| 8 | semicontinuity theorem; cohomology and base change; seesaw theorem | định lý nửa liên tục; đối đồng điều và phép đổi cơ sở; định lý bập bênh |
| 8 | Kodaira-Spencer class; normal sheaf; theorem on formal functions | lớp Kodaira-Spencer; bó pháp; định lý về hàm hình thức |
| 8 | Zariski's connectedness theorem; Stein factorization | định lý liên thông Zariski; phân tích Stein |
| 9 | Hilbert polynomial of a coherent sheaf; numerical polynomial; Snapper polynomial | đa thức Hilbert của bó mạch lạc; đa thức nhận giá trị nguyên; đa thức Snapper |
| 9 | intersection number of line bundles; Gröbner degeneration; Gotzmann number | số giao của các phân thớ đường; suy biến Gröbner; số Gotzmann |
| 10 | algebraic de Rham cohomology; Hodge cohomology; Hodge numbers; Hodge diamond | đối đồng điều de Rham đại số; đối đồng điều Hodge; các số Hodge; hình thoi Hodge |
| 10 | Hodge-to-de Rham spectral sequence; first de Rham Chern class | dãy phổ từ Hodge đến de Rham; lớp Chern de Rham thứ nhất |
| 11 | relative Frobenius morphism; Cartier isomorphism; Witt vectors of length two | cấu xạ Frobenius tương đối; đẳng cấu Cartier; vectơ Witt cắt cụt độ dài hai |
| 11 | scheme liftable to W_2; Kodaira-Akizuki-Nakano vanishing theorem | lược đồ nâng được lên W_2; định lý triệt tiêu Kodaira-Akizuki-Nakano |
| 12 | algebraic cycle; fundamental cycle of a scheme; rational equivalence; Chow group | chu trình đại số; chu trình cơ bản của lược đồ; tương đương hữu tỉ; nhóm Chow |
| 12 | push-forward of cycles; flat pull-back of cycles; degree of a zero-cycle | phép đẩy tới chu trình; phép kéo lùi phẳng của chu trình; bậc của 0-chu trình |
| 13 | Chern class in Chow groups; Segre class; Whitney sum formula | lớp Chern trong nhóm Chow; lớp Segre; công thức tổng Whitney |
| 13 | regular embedding; normal cone of a closed subscheme; deformation to the normal cone | phép nhúng chính quy; nón pháp tuyến của lược đồ con đóng; biến dạng về nón pháp tuyến |
| 13 | Gysin homomorphism; intersection product of cycles; Grothendieck-Riemann-Roch theorem | đồng cấu Gysin; tích giao của chu trình; định lý Grothendieck-Riemann-Roch |

### 5.53 Olympiad geometry (G24)

These words were decided from the plan (docs/plan/94_g24.md) and compared with the registry and with the Vietnamese pages of S12, S16, S19, S23 and G2. They hold for the whole volume. The words of those volumes stay: phương tích của một điểm (power of a point), tứ giác nội tiếp (cyclic quadrilateral), trực tâm (orthocentre), tâm đường tròn nội tiếp (incentre), đường tròn chín điểm (nine-point circle), đường thẳng Euler (Euler line), thẳng hàng (collinear), đồng quy (concurrent), tọa độ trọng tâm (barycentric coordinates), phép đồng dạng xoắn (spiral similarity), phép nghịch đảo (inversion), hai đường tròn trực giao (orthogonal circles), tỉ số kép (cross ratio), hàng điểm điều hòa (harmonic range) and đường đối cực (polar). When a chapter makes a word a registry concept, the registry term rules the text.

Words that need a choice:

- **directed angle**: *góc định hướng*, the word of Vietnamese olympiad books. The sentence "modulo 180°" is *sai khác một bội của 180°* at its first use, and then *theo môđun 180°*.
- **directed length**: *độ dài đại số*, the word of the older Vietnamese school books; S23's directed segment stays *đoạn thẳng có hướng*.
- **homothety**: *phép vị tự*, the word that S12 has for enlargement. S12's enlargement has a positive factor, and G24 says at the definition that the factor may be negative.
- **spiral similarity**: *phép đồng dạng xoắn*, as G2 has it. Many olympiad books say *phép vị tự quay*; the first use names this word too.
- **coaxal circles**: *các đường tròn đồng trục*. The word *chùm* stays for a pencil of lines (*chùm đường thẳng*).
- **excentre**: *tâm đường tròn bàng tiếp*, the parallel of *tâm đường tròn nội tiếp*.
- **pedal triangle**: *tam giác thùy túc*; **orthic triangle**: *tam giác trực tâm*, and at its definition also *tam giác tạo bởi ba chân đường cao*.
- **to chase angles**: *biến đổi góc*, not a word for word form.
- **signed area of a triangle**: *diện tích đại số của tam giác*; S24's signed area under a graph stays *diện tích có dấu*.

Terms that the plan homes, by chapter, with the other words that recur.

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | directed angle; Reim's theorem; form of a figure (configuration) | góc định hướng; định lý Reim; thế hình |
| 1 | to turn counterclockwise; up to a multiple of 180° | quay ngược chiều kim đồng hồ; sai khác một bội của 180° |
| 2 | orthic triangle; antiparallel lines; complete quadrilateral; Miquel point | tam giác trực tâm; hai đường thẳng đối song; tứ giác toàn phần; điểm Miquel |
| 2 | foot of an altitude; midpoint of an arc | chân đường cao; điểm chính giữa của cung |
| 3 | directed length; radical axis; radical centre; coaxal circles | độ dài đại số; trục đẳng phương; tâm đẳng phương; các đường tròn đồng trục |
| 3 | limit point (of a family of circles); line of centres; common tangent | điểm giới hạn; đường nối tâm; tiếp tuyến chung |
| 4 | signed area of a triangle; cevian; Ceva's theorem; Menelaus's theorem; Gergonne point | diện tích đại số của tam giác; đường cevian; định lý Ceva; định lý Menelaus; điểm Gergonne |
| 4 | Newton line; isotomic conjugate; side line (of a triangle) | đường thẳng Newton; điểm liên hợp đẳng cự; đường thẳng chứa cạnh |
| 5 | medial triangle; excircle; excentre; Nagel point | tam giác trung bình; đường tròn bàng tiếp; tâm đường tròn bàng tiếp; điểm Nagel |
| 5 | pedal triangle; Simson line; touch point; Euler's relation | tam giác thùy túc; đường thẳng Simson; tiếp điểm; hệ thức Euler |
| 6 | homothety; centre of similitude (outer, inner); Monge's theorem | phép vị tự; tâm vị tự của hai đường tròn (ngoài, trong); định lý Monge |
| 6 | spiral similarity; similar with the same sense | phép đồng dạng xoắn; đồng dạng cùng hướng |
| 7 | isogonal conjugate; symmedian; symmedian point | điểm liên hợp đẳng giác; đường đối trung; điểm Lemoine |
| 7 | Stewart's theorem; Ptolemy's theorem; Ceva's theorem in sines; Fermat point | định lý Stewart; định lý Ptolemy; định lý Ceva dạng sin; điểm Fermat |
| 8 | unit circle; Napoleon's theorem | đường tròn đơn vị; định lý Napoleon |
| 9 | normalized coordinates; displacement vector | tọa độ chuẩn hóa; vectơ dịch chuyển |
| 9 | signed distance; vector along a line | khoảng cách đại số; vectơ dọc theo đường thẳng (nếu khác vectơ không: vectơ chỉ phương) |
| 9 | normalized triple; not all equal | bộ ba chuẩn hóa; không đồng thời bằng nhau |
| 9 | Conway numbers; triple of powers of the vertices | các số Conway; bộ ba phương tích của các đỉnh |
| 9 | balance point; centre of gravity (mechanics) | điểm thăng bằng; khối tâm |
| 9 | synthetic proof | chứng minh bằng hình học thuần túy (S16: chứng minh tổng hợp) |
| 10 | centre and radius of inversion; inverse point; Steiner chain; arbelos | tâm và bán kính nghịch đảo (không dùng "cực", vì từ đó chỉ pole của Chương 11); điểm nghịch đảo; chuỗi Steiner; hình arbelos |
| 10 | circle of inversion; inverse of A in ω; two inverse points | đường tròn nghịch đảo; điểm nghịch đảo của A đối với ω (dạng dài: khi lấy ω làm đường tròn nghịch đảo); hai điểm nghịch đảo của nhau |
| 10 | fixed point; fixed line or circle | điểm đứng yên (được giữ nguyên); biến thành chính nó, là ảnh của chính nó |
| 10 | twice is once; with O removed; curve | hai lần như không (chỉ là câu dễ nhớ), trong lời văn: mọi điểm trở về chỗ cũ; bỏ đi điểm O; đường cong |
| 10 | closed chain; closes after m rounds; neighbouring circles; kind of tangency | chuỗi khép kín; khép kín sau đúng m vòng; hai đường tròn cạnh nhau; kiểu tiếp xúc |
| 11 | pencil of lines; perspectivity; pole; polar; Apollonius circle; harmonic quadrilateral | chùm đường thẳng; phép phối cảnh; cực; đường đối cực; đường tròn Apollonius; tứ giác điều hòa |
| 11 | Brocard's theorem; butterfly theorem; La Hire's theorem | định lý Brocard; định lý con bướm; định lý La Hire |
| 11 | cross ratio; harmonic range; harmonic pencil; harmonic points on a circle | tỉ số kép; hàng điểm điều hòa; chùm đường thẳng điều hòa; bốn điểm điều hòa trên Γ |
| 11 | harmonic conjugate; harmonic mean; point at infinity | điểm liên hợp điều hòa; trung bình điều hòa; điểm ở vô cực (một cách nói, không viết "vô tận") |
| 11 | self-polar triangle; diagonal points; test with sides; with a ruler only | tam giác tự đối cực; điểm chéo; tiêu chuẩn khác phía; chỉ bằng thước thẳng (không chia vạch) |
| 12 | Pascal's theorem; Brianchon's theorem; Feuerbach's theorem; Feuerbach point | định lý Pascal; định lý Brianchon; định lý Feuerbach; điểm Feuerbach |
| 12 | Pascal line; opposite sides of a hexagon; double vertex | đường thẳng Pascal; hai cạnh đối nhau của lục giác; đỉnh kép (hai điểm kề nhau trùng nhau, cạnh là tiếp tuyến) |
| 12 | hexagon (quadrilateral) circumscribed about ω; kite; rhombus | lục giác (tứ giác) ngoại tiếp ω; hình cánh diều; hình thoi |
| 12 | touch from inside; touch from outside; the turn of the names | tiếp xúc trong; tiếp xúc ngoài; quay vòng tên các điểm |
| 12 | shortlist (of the IMO); Problem G1; Solution 2 | danh sách rút gọn các bài toán đề xuất; Bài G1; Lời giải 2 (trong trích dẫn) |

### 5.54 Convex analysis (C17)

These words were decided from the plan (docs/plan/92_c17.md) and compared with the registry and with the Vietnamese pages of C4 and N7. They hold for the whole volume. The words of those volumes stay: tập cực (polar set), nón đối ngẫu (dual cone), dưới gradient (subgradient), dưới vi phân (subdifferential), hàm liên hợp (conjugate), trên đồ thị (epigraph), hàm chỉ của một tập (indicator function), khe đối ngẫu (duality gap), đối ngẫu mạnh (strong duality), toán tử gần kề (proximal operator), bao Moreau (Moreau envelope), không giãn chặt (firmly nonexpansive), hàm chắn (barrier), tự tương hợp (self-concordant), đường trung tâm (central path), phương pháp bám đường (path-following method), độ giảm Newton (Newton decrement), quy hoạch nửa xác định (semidefinite program), nón tiếp xúc (tangent cone) and nón pháp tuyến (normal cone).

These words have no firm source and wait for a native reader (#2560): infimal convolution, recession cone, quasi-relative interior, coderivative, metric regularity, epi-convergence, spindle, spectrahedron, facial reduction, exposing vector, nice cone, singularity degree, hyperbolicity cone, derivative cone, universal barrier, entropic barrier, self-scaled barrier, subreflexive, regularly convex, partially finite convex program, hemicontinuous, demiclosedness principle and governing sequence.

Words that need a choice:

| English | Vietnamese |
|---|---|
| polar cone; polar set; one-sided polar | nón cực; tập cực; tập cực một phía. Nón đối ngẫu is the dual cone, and the two differ by a sign |
| resolvent (of a monotone operator) | giải thức, as in N7. The first use in a chapter has toán tử đơn điệu |
| barrier (function); barrier (obstacle to a proof) | hàm chắn; rào cản, as in D14 |
| support function; support point; supporting functional | hàm tựa; điểm tựa; phiếm hàm tựa |
| proper (function); proper cone | chính thường; nón chính thường, which is closed, has interior points and contains no line |
| closure of a function; closed convex hull | bao đóng của hàm; bao lồi đóng |
| to be attained (a value) | đạt được |
| qualification (condition) | điều kiện chính quy của ràng buộc |
| saddle point; saddle function | điểm yên ngựa; hàm yên ngựa |
| set-valued operator; graph; domain; range | toán tử đa trị; đồ thị; miền hữu hiệu; miền giá trị |
| maximal (operator); maximal (element) | cực đại |
| descent method; forward-backward method; splitting | phương pháp giảm; phương pháp tiến-lùi; phép tách |
| shadow sequence | dãy bóng |
| firmly nonexpansive; averaged; co-coercive | không giãn chặt; trung bình hóa; đồng bức |
| flow; contraction semigroup | dòng; nửa nhóm co |
| facet; face; exposed face | mặt tối đa; mặt; mặt lộ, as in C7 |
| edge path; diameter of a polyhedron | đường đi theo cạnh; đường kính của tập đa diện |
| bit size; relaxation | độ dài bit; nới lỏng |
| slack; slack vector | phần bù; vectơ bù, as in C4 |
| strict point; strictly feasible point (of a program) | điểm ngặt; điểm chấp nhận được ngặt |
| slice; shadow; lift | lát cắt; bóng; phép nâng |
| weak infeasibility; strong infeasibility | vô nghiệm yếu; vô nghiệm mạnh |
| certificate | chứng chỉ, as in C4 and D12 |
| eigenvalues of a point (hyperbolic polynomial) | trị riêng của một điểm |
| ruler; wall (Chapter 11) | thước đo; vách |
| cone order; conic linear system; absolute polar | thứ tự nón; hệ tuyến tính nón; tập cực tuyệt đối, the polar of N7 |
| adjoint of a linear map; the alternative (Farkas) | toán tử liên hợp, as in N7; định lý luân phiên, as in C4 |
| subreflexive; regularly convex; partially finite convex program (notes of Chapter 1) | dưới phản xạ; lồi chính quy; quy hoạch lồi hữu hạn một phần |
| decomposable space; normal integrand (Chapter 2) | không gian phân tích được; hàm dưới dấu tích phân chuẩn tắc |
| strict epigraph; Lipschitz envelope; affine minorant | trên đồ thị ngặt; bao Lipschitz; cận dưới afin, as in C4 |
| well; bridge (the common tangent segment of a figure) | giếng; đoạn nối |
| active piece, active function of a maximum | mảnh tích cực, hàm tích cực, as in C4 |
| chain of pairs; truncated point | dãy cặp; điểm cắt cụt |
| one-sided directional derivative; Fenchel-Young gap | đạo hàm một phía theo hướng; khe Fenchel-Young |
| Šmulian's test; strong or weak differentiability space (Asplund's words) | tiêu chuẩn Šmulian; không gian khả vi mạnh hoặc yếu |
| oriented area | diện tích có hướng |
| exact at a point (infimal convolution, Chapter 4) | chính xác tại z |
| transport plan; expected payment | kế hoạch vận tải; khoản trả kỳ vọng |
| convexlike; concavelike (Fan's words) | kiểu lồi; kiểu lõm |
| resolving multipliers (Kantorovich's words) | nhân tử giải |
| polyhedral function; wall of a taut string | hàm đa diện; vách |
| variational analysis; integrand; filtering | giải tích biến phân; hàm dưới dấu tích phân; phép lọc |
| short step; long step; predictor; corrector | bước ngắn; bước dài; bước dự báo; bước hiệu chỉnh |
| scaling point | điểm co giãn |
| milestone; stated without proof | cột mốc; chỉ phát biểu |

Terms that the plan homes, by chapter.

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | dual pair; algebraic interior; quasi-relative interior | cặp đối ngẫu; phần trong đại số; phần trong tựa tương đối |
| 1 | bipolar theorem; polar cone; recession cone | định lý song cực; nón cực; nón lùi xa |
| 1 | support point of a convex set; Bishop-Phelps theorem; Krein-Šmulian theorem | điểm tựa của một tập lồi; định lý Bishop-Phelps; định lý Krein-Šmulian |
| 2 | proper convex function; lower semicontinuous function; Fenchel-Moreau theorem | hàm lồi chính thường; hàm nửa liên tục dưới; định lý Fenchel-Moreau |
| 2 | infimal convolution; recession function; convex integral functional | tích chập infimum; hàm lùi xa; phiếm hàm tích phân lồi |
| 3 | ε-subdifferential; Ekeland's variational principle; cyclically monotone set | ε-dưới vi phân; nguyên lý biến phân Ekeland; tập đơn điệu tuần hoàn |
| 3 | Asplund space; duality mapping | không gian Asplund; ánh xạ đối ngẫu chuẩn tắc, since ánh xạ đối ngẫu is the dual map of A2 |
| 4 | perturbation function; Fenchel-Rockafellar duality; Robinson-Ursescu theorem | hàm nhiễu; đối ngẫu Fenchel-Rockafellar; định lý Robinson-Ursescu |
| 4 | Attouch-Brezis condition; Sion's minimax theorem; Toland duality | điều kiện Attouch-Brezis; định lý minimax Sion; đối ngẫu Toland |
| 5 | monotone operator; maximally monotone operator; Fitzpatrick function | toán tử đơn điệu; toán tử đơn điệu cực đại; hàm Fitzpatrick |
| 5 | resolvent of a monotone operator; Yosida approximation; Fejér monotone sequence | giải thức của toán tử đơn điệu; xấp xỉ Yosida; dãy đơn điệu Fejér |
| 5 | averaged operator; Krasnosel'skiĭ-Mann iteration; proximal point algorithm | toán tử trung bình hóa; phép lặp Krasnosel'skiĭ-Mann; thuật toán điểm gần kề |
| 5 | Douglas-Rachford splitting; gradient flow of a convex function | phép tách Douglas-Rachford; dòng gradient của hàm lồi |
| 5 | hemicontinuous; locally bounded; single-valued | hemi-liên tục; bị chặn địa phương; đơn trị |
| 5 | coercive operator; coercive function; inclusion $0 \in A x$; zero of an operator | toán tử cưỡng bức; hàm bức; bao hàm thức $0 \in A x$; không điểm của toán tử |
| 5 | reflected resolvent; governing sequence; shadow sequence; merged sequence | giải thức phản xạ; dãy chính; dãy bóng; dãy trộn |
| 5 | weak cluster point; demiclosedness principle; element of least norm | điểm tụ yếu; nguyên lý nửa đóng; phần tử có chuẩn nhỏ nhất |
| 5 | explicit step; implicit step; ramp; to credit to | bước hiện; bước ẩn; hàm dốc; ghi công cho |
| 6 | generalized directional derivative; Clarke subdifferential; Fréchet normal cone | đạo hàm theo hướng suy rộng; dưới vi phân Clarke; nón pháp tuyến Fréchet |
| 6 | limiting normal cone; limiting subdifferential; extremal principle for closed sets | nón pháp tuyến giới hạn; dưới vi phân giới hạn; nguyên lý cực trị cho các tập đóng |
| 6 | metric regularity; Lyusternik-Graves theorem; coderivative; epi-convergence | tính chính quy mêtric; định lý Lyusternik-Graves; đối đạo hàm; hội tụ epi |
| 6 | fuzzy sum rule; push (of a set); inward corner | quy tắc tổng mờ, with the English word at the first use; phép đẩy; góc lõm |
| 6 | desingularizing function; subanalytic function; gradient curve | hàm khử kỳ dị; hàm dưới giải tích; đường gradient |
| 6 | recovery sequence; infimal convergence; common minorant | dãy khôi phục; hội tụ infimum; cận dưới chung |
| 6 | descent sequence; descent path; first exit time; penalty method | dãy sinh bởi phương pháp giảm; đường giảm; thời điểm thoát đầu tiên; phương pháp phạt |
| 6 | base point (of a normal cone or subgradient); horizontal normal; cusp | điểm cơ sở; pháp tuyến nằm ngang; điểm lùi |
| 7 | strict complementarity; Hoffman's error bound; bit size of a linear program | tính bù chặt; chặn sai số Hoffman; độ dài bit của quy hoạch tuyến tính |
| 7 | Hirsch conjecture; spindle; smoothed analysis | giả thuyết Hirsch; đa diện con thoi; phân tích trơn hóa |
| 7 | walk (of edges); path; pivot; orthant | hành trình; đường đi; phép xoay; góc tọa độ không âm |
| 7 | tight row; redundant, irredundant row; zero row | hàng chặt; hàng thừa, không thừa; hàng bằng không |
| 7 | wedge (in the plane); wedge (construction); one-point suspension; tilt | miền góc; hình nêm; phép treo một điểm; phép nghiêng |
| 7 | apex (of a spindle); apex (of a pyramid); prismatoid | đỉnh mút; đỉnh chóp; prismatoid, defined at the first use |
| 7 | cut (of an ellipsoid); cut (by a half-space); improving neighbor; tie | nhát cắt; phép cắt; đỉnh kề tốt hơn; trường hợp hòa |
| 7 | quasi-polynomial; 0/1 polytope; transportation polytope | tựa đa thức; đa diện lồi 0/1; đa diện vận tải |
| 7 | shadow-vertex method; optimal partition; strictly complementary pair | phương pháp đơn hình đỉnh bóng; phân hoạch tối ưu; cặp bù chặt |
| 8 | conic program; Lorentz cone; exponential cone; power cone | quy hoạch nón; nón Lorentz; nón mũ; nón lũy thừa |
| 8 | conic representation; spectrahedron; spectrahedral shadow; linear matrix inequality | biểu diễn nón; phổ diện; bóng của phổ diện; bất đẳng thức ma trận tuyến tính |
| 8 | S-lemma; robust linear program; symmetric cone; Euclidean Jordan algebra | S-bổ đề; quy hoạch tuyến tính bền vững; nón đối xứng; đại số Jordan Euclid |
| 8 | fold; system of k folds; tower of folds; level; lift (extra variable) | phép gấp; hệ k phép gấp; tháp các phép gấp; tầng; biến phụ |
| 8 | pointed cone; homogeneous cone; extreme ray; strict point | nón nhọn; nón thuần nhất; tia cực biên; điểm ngặt |
| 8 | joint image; S-procedure; robust constraint; nominal | ảnh đồng thời; thủ tục S; ràng buộc bền vững; danh định |
| 8 | elliptope; stadium; enlargement by the factor c | elliptope; hình sân vận động; nới rộng theo hệ số c |
| 8 | idempotent; spin factor; Jordan-isomorphic; spectral function | phần tử lũy đẳng; nhân tử spin; đẳng cấu Jordan; hàm phổ |
| 9 | conic duality theorem; weakly infeasible system; minimal face; facially exposed cone | định lý đối ngẫu nón; hệ vô nghiệm yếu; mặt tối thiểu; nón có mọi mặt lộ |
| 9 | nice cone; exposing vector; facial reduction; singularity degree | nón đẹp; vectơ làm lộ mặt; phép rút gọn mặt; bậc kỳ dị |
| 9 | duality gap; infeasible (a system); infeasible (a program) | khe đối ngẫu; vô nghiệm; không có điểm chấp nhận được |
| 9 | value cone; reduced dual; extended dual; Ramana's dual | nón giá trị; quy hoạch đối ngẫu rút gọn; đối ngẫu mở rộng; đối ngẫu Ramana |
| 9 | chain (of faces); chain system; error bound; residual | xích (các mặt); hệ xích; chặn sai số; phần dư |
| 9 | partial matrix; matrix completion; chordal graph | ma trận bộ phận; hoàn thiện ma trận; đồ thị dây cung |
| 9 | doubly exponential; semidefinite feasibility problem | mũ kép; bài toán quyết định tính chấp nhận được của hệ nửa xác định |
| 10 | hyperbolic polynomial; hyperbolicity cone; derivative cone | đa thức hyperbolic; nón hyperbolic; nón đạo hàm |
| 10 | determinantal representation; generalized Lax conjecture; hyperbolic program | biểu diễn định thức; giả thuyết Lax tổng quát; quy hoạch hyperbolic |
| 10 | real zero polynomial; basis generating polynomial; interlacing | đa thức chỉ có không điểm thực; đa thức sinh theo cơ sở; xen kẽ |
| 10 | polarization; majorization; symmetric pencil; spectrahedral cone | dạng phân cực; quan hệ trội (bị trội); chùm ma trận đối xứng; nón phổ diện |
| 11 | local norm; Dikin ellipsoid; self-concordant barrier; barrier parameter | chuẩn địa phương; ellipsoid Dikin; hàm chắn tự tương hợp; tham số của hàm chắn |
| 11 | analytic centre; logarithmically homogeneous barrier; conjugate barrier | tâm giải tích; hàm chắn thuần nhất lôgarit; hàm chắn liên hợp |
| 11 | universal barrier; entropic barrier | hàm chắn phổ dụng; hàm chắn entropy |
| 11 | damped step; full step; Newton decrement; semiboundedness | bước tắt dần; bước đầy đủ; độ giảm Newton; tính nửa bị chặn |
| 11 | Minkowski function (at a point); corner of order k; recession direction | hàm Minkowski; góc cấp k; hướng lùi xa |
| 11 | log-concave; marginal; third moment; layer-cake formula; canonical barrier | lõm loga; phân phối biên; mômen bậc ba; công thức bánh nhiều tầng; hàm chắn chính tắc |
| 12 | central path of a conic program; self-scaled barrier | đường trung tâm của quy hoạch nón; hàm chắn tự co giãn |
| 12 | Nesterov-Todd direction; tropical central path | hướng Nesterov-Todd; đường trung tâm nhiệt đới |
| 12 | auxiliary path; switch (of the path); self-dual embedding; homogeneous model | đường phụ; bước chuyển; phép nhúng tự đối ngẫu; mô hình thuần nhất |
| 12 | purification; logarithmic glasses; proximity; scaled matrix; admissible | phép làm sạch; kính lôgarit; độ gần; ma trận đã co giãn; hợp lệ |
| 12 | wide neighbourhood; duality measure; room (for longer steps); preprint | lân cận rộng; độ đo đối ngẫu; dư địa; bản thảo |

### 5.55 Boolean functions (D9)

These words were decided from the plan (docs/plan/91_d9.md) and compared with the registry and with the Vietnamese pages of D4, D14, P3 and P8. They hold for the whole volume. The words of those volumes stay: hàm Boole (Boolean function), xác suất tới hạn (critical probability), ngưỡng kỳ vọng (expectation threshold), ngưỡng sắc (sharp threshold), ngưỡng thô (coarse threshold), tập trên with its form họ tăng (up-set), bất đẳng thức Harris (Harris's inequality), phép thử tính tuyến tính (linearity test), đa số (majority), hàm chẵn lẻ (parity function), chứng chỉ (certificate), nhiễu (noise), nửa không gian (halfspace), vectơ Gauss (Gaussian vector), phép ghép cặp (coupling) and giả thuyết trò chơi duy nhất (unique games conjecture).

These words have no firm source and wait for a native reader (#2560): bent function, tribes function, dictator, junta, noise stability, noise sensitivity, pivotal coordinate, block sensitivity, spectral concentration, small-set expansion, level-k inequality, "majority is stablest" and invariance principle for polynomials.

Words that need a choice:

| English | Vietnamese |
|---|---|
| cube; Boolean cube; hypercube (the graph) | hình lập phương; hình lập phương Boole; đồ thị siêu lập phương, as in D3. Khối lập phương is the solid body |
| bit; sign; "true"; "false" | bit; dấu; "đúng"; "sai" |
| character (of the cube) | đặc trưng, as in N8 |
| weight (at a degree); degree | trọng lượng; bậc. Trọng số is a weight of a voter or of a linear threshold function |
| restriction (of a function on bits); random restriction | hạn chế; hạn chế ngẫu nhiên. Thu hẹp stays for the restriction of a map to a set |
| majority; tribes; dictator; parity | hàm đa số; hàm bộ lạc; hàm độc tài; hàm chẵn lẻ |
| recursive majority; address function | hàm đa số đệ quy; hàm địa chỉ |
| influence; total influence; influence of a coordinate | độ ảnh hưởng; tổng độ ảnh hưởng; độ ảnh hưởng của một tọa độ. Hàm ảnh hưởng is the influence function of P7 |
| pivotal; pivotal coordinate | then chốt; tọa độ then chốt |
| sensitivity (of a Boolean function); sensitive bit; block | độ nhạy; bit nhạy; khối |
| noise sensitivity; noise sensitive | độ nhạy với nhiễu; nhạy với nhiễu |
| noise stability; noise stable | độ ổn định với nhiễu; ổn định với nhiễu |
| ρ-correlated | tương quan với hệ số ρ |
| query (to a table); example (for learning) | câu hỏi, as in D14; ví dụ |
| test; to accept; to reject | phép thử; chấp nhận; bác bỏ. Kiểm định is a statistical test |
| distance (between functions); ε-close; ε-far | khoảng cách; ε-gần; ε-xa |
| concentrated up to degree d | tập trung đến bậc d |
| hypothesis (of a learner) | giả thuyết của thuật toán học |
| linear threshold function; halfspace | hàm ngưỡng tuyến tính; nửa không gian. Hàm ngưỡng alone is the threshold function of D4 |
| candidate; vote; ranking; election | ứng viên; phiếu; thứ tự xếp hạng; cuộc bầu cử |
| rational result; circle (of Condorcet) | kết quả hợp lý; vòng quẩn |
| hypercontractive; hypercontractivity | siêu co; tính siêu co, as in D4 |
| tail; level | đuôi; mức |
| biased bit; p-biased | bit lệch; lệch p |
| window (of a threshold) | cửa sổ |
| transitive (function, up-set) | bắc cầu |
| Gaussian space; Gaussian variable | không gian Gauss; biến Gauss |
| replacement method | phương pháp thay thế, as in P3 |
| plurality; the plurality question | đa số tương đối; câu hỏi về hàm đa số tương đối |
| cut; maximum cut | lát cắt; lát cắt cực đại |
| open (problem); stated | mở; chỉ phát biểu |

Terms that the plan homes, by chapter.

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | Boolean cube; character of the cube; Fourier expansion on the cube | hình lập phương Boole; đặc trưng của hình lập phương Boole; khai triển Fourier trên hình lập phương Boole |
| 1 | Fourier weight; convolution on the cube; random restriction | trọng lượng Fourier; tích chập trên hình lập phương Boole; hạn chế ngẫu nhiên |
| 1 | dictator function; bent function; uncertainty principle on the cube | hàm độc tài; hàm bent; nguyên lý bất định trên hình lập phương Boole |
| 2 | influence of a coordinate; pivotal coordinate; total influence | độ ảnh hưởng của một tọa độ; tọa độ then chốt; tổng độ ảnh hưởng |
| 2 | discrete derivative on the cube; Poincaré inequality on the cube | đạo hàm rời rạc trên hình lập phương Boole; bất đẳng thức Poincaré trên hình lập phương Boole |
| 2 | edge isoperimetric inequality of the cube; tribes function | bất đẳng thức đẳng chu theo cạnh của hình lập phương Boole; hàm bộ lạc |
| 3 | decision tree for a Boolean function; certificate complexity; sensitivity of a Boolean function | cây quyết định của hàm Boole; độ phức tạp chứng chỉ; độ nhạy của hàm Boole |
| 3 | block sensitivity; Fourier degree; Huang's sensitivity theorem | độ nhạy theo khối; bậc Fourier; định lý độ nhạy của Huang |
| 4 | ρ-correlated inputs; noise operator; noise stability; noise sensitivity | hai đầu vào tương quan với hệ số ρ; toán tử nhiễu; độ ổn định với nhiễu; độ nhạy với nhiễu |
| 4 | Condorcet paradox; Arrow's theorem for three candidates; linear threshold function | nghịch lý Condorcet; định lý Arrow cho ba ứng viên; hàm ngưỡng tuyến tính |
| 5 | BLR test; self-correction; dictator test | phép thử BLR; phép tự sửa; phép thử hàm độc tài |
| 5 | spectral concentration; learning under the uniform distribution; low-degree algorithm | sự tập trung phổ; học dưới phân phối đều; thuật toán bậc thấp |
| 5 | width of a DNF formula; Goldreich-Levin algorithm; Fourier 1-norm | độ rộng của công thức DNF; thuật toán Goldreich-Levin; 1-chuẩn Fourier |
| 6 | Bonami lemma; hypercontractive inequality; two-point inequality | bổ đề Bonami; bất đẳng thức siêu co; bất đẳng thức hai điểm |
| 6 | small-set expansion of the noisy cube; level-k inequality; Friedgut-Kalai-Naor theorem | tính nở của các tập nhỏ trên hình lập phương có nhiễu; bất đẳng thức mức k; định lý Friedgut-Kalai-Naor |
| 7 | Kahn-Kalai-Linial theorem; Talagrand's influence inequality; transitive function | định lý Kahn-Kalai-Linial; bất đẳng thức Talagrand về độ ảnh hưởng; hàm bắc cầu |
| 7 | Benjamini-Kalai-Schramm theorem; junta; Friedgut's junta theorem | định lý Benjamini-Kalai-Schramm; junta; định lý junta của Friedgut |
| 8 | p-biased Fourier basis; Margulis-Russo formula | cơ sở Fourier lệch p; công thức Margulis-Russo |
| 8 | Friedgut-Kalai theorem; coarse threshold | định lý Friedgut-Kalai; ngưỡng thô |
| 9 | Gaussian space; Gaussian noise operator; Hermite expansion | không gian Gauss; toán tử nhiễu Gauss; khai triển Hermite |
| 9 | Gaussian hypercontractivity; invariance principle for multilinear polynomials | tính siêu co Gauss; nguyên lý bất biến cho đa thức đa tuyến tính |
| 9 | influence in a multilinear polynomial | độ ảnh hưởng trong một đa thức đa tuyến tính |
| 10 | Gaussian noise stability of a halfspace; Borell's noise stability theorem | độ ổn định với nhiễu Gauss của một nửa không gian; định lý Borell về độ ổn định với nhiễu |
| 10 | majority is stablest theorem; low-degree influence; dictator test for maximum cut | định lý "hàm đa số là ổn định nhất"; độ ảnh hưởng bậc thấp; phép thử hàm độc tài cho lát cắt cực đại |
| 7 | first-passage percolation; read-once formula | mô hình thấm với thời gian đi qua đầu tiên; công thức đọc một lần |
| 10 | quadrant function | hàm góc phần tư |

### 5.56 Topos theory (F10)

These words were decided from the plan (docs/plan/93_f10.md) and compared with the registry and with the Vietnamese pages of F6, F2, F9, G13 and G14. They hold for the whole volume. The words of F6 stay: vật (object), vật con (subobject), tiền bó (presheaf), bó (sheaf), thớ (stalk), bó hóa (sheafification), đơn cấu, toàn cấu, phép liên hợp, đối giới hạn lọc (filtered colimit) and phạm trù đóng Descartes. The words of F9 stay for forcing.

These words have no firm source and wait for a native reader (#2560): topos and site (both kept as nouns), sieve, frame (of open sets), effective equivalence relation, comparison lemma, flat functor, filterquotient, tripos, assembly, modest set, realizer, collapse topos, bridge.

Words that need a choice:

| English | Vietnamese |
|---|---|
| topos; toposes; Grothendieck topos; elementary topos | topos, not translated; các topos; topos Grothendieck; topos sơ cấp |
| site; small site; site of rings; site of definition | site, not translated, explained at the first use as a category with a notion of cover; site nhỏ; site các vành; site xác định topos |
| sieve; covering sieve; closed sieve | sàng; sàng phủ; sàng đóng. The sieve of number theory has the same word and never stands near |
| to cover; covering family; cover | phủ; họ phủ; phủ |
| stage; restriction along an arrow | giai đoạn; hạn chế theo một mũi tên |
| varying set | tập biến thiên |
| truth value; object of truth values | giá trị chân lý; vật các giá trị chân lý |
| subobject classifier; classifying map | bộ phân loại vật con; ánh xạ phân loại |
| power object; membership relation; singleton map | vật tập lũy thừa; quan hệ thuộc; ánh xạ tập một phần tử. Vật lũy thừa is the exponential object of F6, and tập lũy thừa is the power set of F1 |
| global element; global section | phần tử toàn cục; lát cắt toàn cục |
| section (of a sheaf); section (of an epi) | lát cắt; nghịch đảo phải, as in F6, so that the two never have one word |
| slice category; slice topos | phạm trù lát cắt; topos lát cắt. Write the full name each time: lát cắt without the noun means only a section |
| stalk; fibre of a map | thớ; thớ. Write "thớ của bó" and "thớ của ánh xạ" where both occur |
| pullback of two maps (the object); pullback of an arrow, a sieve or a subobject | tích thớ; kéo lùi, as in F6 |
| to preserve (limits, order); to fix | bảo toàn; giữ cố định |
| exactly for; if and only if | khi và chỉ khi. Do not write "đúng với" for "exactly for" |
| frame; map of frames | khung; ánh xạ khung |
| Heyting algebra; Heyting implication; regular element | đại số Heyting; phép kéo theo Heyting; phần tử chính quy |
| excluded middle; Boolean topos | luật bài trung; topos Boole |
| basis for a topology on a category | cơ sở của một tôpô Grothendieck |
| matching family; amalgamation; to glue | họ tương thích; phần tử dán; dán |
| separated presheaf; separated object | tiền bó tách; vật tách |
| locally surjective; locally injective | toàn ánh địa phương; đơn ánh địa phương |
| associated sheaf; plus construction | bó liên kết; phép dựng cộng |
| stable under pullback | ổn định qua kéo lùi |
| disjoint coproduct; kernel pair; effective equivalence relation | đối tích rời; cặp hạt nhân; quan hệ tương đương hữu hiệu |
| generating set of objects | tập sinh các vật |
| natural numbers object | vật số tự nhiên |
| well-pointed topos | topos có đủ phần tử toàn cục |
| internal language; internal logic; stage by stage | ngôn ngữ nội tại; logic nội tại; theo từng giai đoạn |
| formula in context; sequent in context; empty sort | công thức trong ngữ cảnh; dãy suy diễn trong ngữ cảnh, as in F7 and F13; loại rỗng |
| geometric morphism; inverse image; direct image | cấu xạ hình học; ảnh ngược; ảnh trực tiếp, as in F6 |
| flat functor; filtering functor | hàm tử phẳng; hàm tử lọc |
| point of a topos; enough points; sober space | điểm của topos; đủ điểm; không gian sober |
| torsor in a topos | torsor trong topos, as in G14 |
| surjection and embedding (of toposes); subtopos | phép toàn ánh hình học; phép nhúng hình học; topos con |
| closure operator; dense subobject; closed subobject | toán tử bao đóng; vật con trù mật; vật con đóng |
| double negation topology | tôpô phủ định kép |
| condition (in a poset of finite partial functions) | điều kiện, as in F9 |
| generic; generic model; generic subobject | generic; mô hình generic; vật con generic, as in F9 |
| constant sheaf | bó hằng |
| geometric formula; geometric theory; coherent theory | công thức hình học; lý thuyết hình học; lý thuyết mạch lạc |
| classifying topos; object classifier | topos phân loại; topos phân loại vật |
| syntactic category; syntactic site | phạm trù cú pháp; site cú pháp |
| Morita equivalence of theories; bridge | tương đương Morita của các lý thuyết; cầu nối |
| partial combinatory algebra; combinator | đại số tổ hợp tử bộ phận; tổ hợp tử |
| realizer; to realize; tracked map | phần tử hiện thực hóa; hiện thực hóa; ánh xạ có phần tử theo dõi |
| assembly; modest set; partial equivalence relation | assembly, not translated; tập khiêm tốn; quan hệ tương đương bộ phận |
| tripos; realizability topos; effective topos | tripos; topos hiện thực hóa; topos hữu hiệu |
| milestone; stated without proof | cột mốc; chỉ phát biểu |
| reflexive graph; discrete graph; ends of an edge | đồ thị phản xạ; đồ thị rời rạc; đầu mút |
| meet; join; distributive lattice; down-set | giao; hợp; dàn phân phối; tập dưới |
| maximal sieve; change of stages; disjoint union | sàng cực đại; đổi giai đoạn; hợp rời |
| idempotent; split idempotent; retract; projective object | mũi tên lũy đẳng; mũi tên lũy đẳng chẻ; co rút; vật xạ ảnh |
| generated sieve; trivial topology; largest topology; finest topology | sàng sinh bởi một họ; tôpô tầm thường; tôpô lớn nhất; tôpô mịn nhất |
| maximality, stability, transitivity (the axioms) | tính cực đại, tính ổn định, tính bắc cầu |
| open cover topology; join topology; dense below; condition on squares | tôpô phủ mở; tôpô hợp; trù mật dưới; điều kiện hình vuông |
| locale | locale, not translated, as in the registry (topos locale) |
| colimit sieve; colimit cocone | sàng đối giới hạn; đối nón đối giới hạn |
| separated for $S$; sheaf for $S$ | tách đối với $S$; bó đối với $S$ |
| jointly surjective | toàn ánh đồng thời, explained at the first use: the union of the images is the target |
| Zariski cover; finitely presented ring; localization at $f$; inverting an element | phủ Zariski; vành có trình bày hữu hạn; địa phương hóa tại $f$; làm khả nghịch một phần tử |
| unit (of a ring); unit ideal; zero ring; underlying set | phần tử khả nghịch; iđêan đơn vị; vành không; tập nền |
| minimal element; countable cover; binary word; trace (of a cover on a smaller set) | phần tử tối tiểu; phủ đếm được; từ nhị phân; vết |
| coverage (in the notes); method of descent; universes (of Grothendieck) | hệ phủ (coverage), no firm source; phương pháp hạ xuống; các vũ trụ Grothendieck, against vũ trụ kiểu of type theory |
| the "not not" topology | tôpô phủ định kép, tôpô của “không không” |
| preprint; seminar | bản tiền ấn phẩm; xêmina |
| locally bounded; locally equal; local family; hypercovering | bị chặn địa phương; bằng nhau địa phương; họ địa phương; siêu phủ (hypercovering), no firm source |
| unit (of the plus construction and of sheafification); comparison map | đơn vị, as the unit of an adjunction in F6; ánh xạ so sánh |
| locally bijective; local isomorphism; image sieve | song ánh địa phương; đẳng cấu địa phương, after đơn ánh and toàn ánh địa phương; sàng ảnh |
| exchange law (of finite limits and filtered colimits) | luật giao hoán, from "giao hoán với" for "commute with" |
| continuous logarithm; principal logarithm | lôgarit liên tục; lôgarit chính, as in F6 Chapter 12 |
| union of subsheaves at each stage; join of subsheaves | hợp theo từng giai đoạn; hợp, as in Chapter 1 for join |
| induced topology; universal image | tôpô cảm sinh; ảnh phổ dụng |
| site of orbits; fixed point; representative (of an orbit) | site các quỹ đạo; điểm bất động; đại diện |
| separable closure; étale site | bao đóng tách được; site étale, as in the notes of Chapter 2 |
| basic open set; common refinement; open and closed | tập mở cơ sở; phủ chung mịn hơn cả hai; vừa mở vừa đóng |
| pattern of equalities; chain of generating steps | mẫu đẳng thức; xích các bước sinh |
| the sieve on which two elements agree | sàng mà trên đó chúng trùng nhau, a phrase and no term |
| sum (Giraud's word for a coproduct); summand; split the domain | tổng, as for the sum of sets; hạng tử; chia nguồn |
| disjoint and stable; strict initial object | rời và ổn định, after ổn định qua kéo lùi; vật đầu ngặt, as in dừng ngặt and monoidal ngặt |
| jointly epic; generator; generate; separating set | toàn cấu đồng thời, after toàn ánh đồng thời; vật sinh; sinh, after vật sinh xạ ảnh; tập tách, after tập đối tách |
| subterminal object | vật dưới cuối (subterminal), no firm source, after dưới chính tắc |
| presentation; present; relations (of a presentation) | phép trình bày; trình bày; các quan hệ |
| test; pass; fail (a test); fail (a condition) | phép thử; đạt; không đạt; không thỏa mãn |
| triple; tuple; structure map | bộ ba; bộ; ánh xạ cấu trúc |
| gluing data; gluing rule; lift (of an arc) | dữ liệu dán; quy tắc dán; cung nâng |
| one to one; test maps; equality relation | đơn ánh; các ánh xạ thử; quan hệ bằng nhau |
| first half of (G4); sheaves are exact | nửa đầu của (G4); các bó là khớp |
| finitary extensive category; universal (in the sense of SGA 4) | phạm trù mở rộng hữu hạn (finitary extensive), no firm source, after có tính mở rộng; phổ dụng |
| non-examples; down-set | phản ví dụ; tập dưới, as in Chapter 2 |
| image factorization; cokernel pair; reflexive coequalizer | phân tích ảnh; cặp đối hạt nhân, after cặp hạt nhân of Chapter 4; bộ đối cân bằng phản xạ, after cặp phản xạ |
| name (of a relation); graph (of a map); inverse image (of a subobject) | tên; đồ thị; ảnh ngược, as for geometric morphisms |
| retraction; section (of a map in sets) | phép co rút, after co rút; nghịch đảo phải, as for the section of an epi |
| monadicity; free topos | tính đơn tử, after có tính đơn tử; topos tự do |
| recursion with parameters; nondegenerate; truncated subtraction | đệ quy có tham số; không suy biến, after topos suy biến of Chapter 4; phép trừ cắt cụt |
| internal Heyting algebra; truth table; single-valued (relation) | đại số Heyting nội tại, after quan hệ tương đương nội tại; bảng chân trị; đơn trị |
| cycle type; partner (in a relation) | kiểu chu trình; phần tử tương ứng, a phrase and no term |
| partial map; injective object; evaluation (map) | ánh xạ bộ phận, after hàm bộ phận; vật nội xạ; phép lấy giá trị, as in F6 Chapter 6 |
| axiom of replacement; bounded comprehension; proper class | tiên đề thay thế; tiên đề tách bị chặn, after tiên đề tách of F3; lớp thực sự |
| filterquotient (Chapter 5 notes) | thương của topos theo bộ lọc (filterquotient) at the first use, no firm source |
| force; hold at a stage; fail (of a formula at a stage) | cưỡng bức, after F9 and the Kripke forcing of F7; đúng tại; không đúng (Chapter 6) |
| valid (in a topos); true; derivable; provable | hằng đúng, after hằng đúng logic of F2, here for one topos; đúng; suy dẫn được; chứng minh được |
| clause (of the Kripke-Joyal theorem); stable and local | mục, as in 5.21 (F9 has điều khoản); ổn định và địa phương |
| type; sort; term; witness | kiểu; loại, as in loại rỗng above; hạng thức, as in F2; nhân chứng, as in F2 |
| interpretation; meaning (of a formula); generalized element | phép diễn giải; nghĩa; phần tử suy rộng |
| comprehension; extensionality; unique choice; total relation | tiên đề tách, as in F3; tính ngoại diên; phép chọn duy nhất; quan hệ toàn phần |
| connective; conjunction; disjunction; weakening; cut (rule) | phép nối; phép hội; phép tuyển; phép làm yếu, as in F7 and F13; phép cắt, as in F7, kept apart from lát cắt Dedekind |
| shadow (image under a projection); column; zero (of a function); invertible | bóng; cột; không điểm; khả nghịch |
| inhabited; rounded; disjoint; located (cut) | có phần tử; không có đầu mút, after đầu mút in N1; rời nhau; định vị (điều kiện định vị) |
| one-sided cut; lower part, upper part (of a cut); lower semicontinuous | lát cắt một phía; phần dưới, phần trên; nửa liên tục dưới |
| approximate root; exact root; Cauchy reals; modulus of convergence | nghiệm xấp xỉ; nghiệm chính xác, not nghiệm đúng, which reads as a true root; số thực Cauchy; môđun hội tụ |
| intermediate value theorem; supremum; uniform continuity; field axiom | định lý giá trị trung gian; cận trên đúng; tính liên tục đều; tiên đề trường |
| locally constant; indicator function; open neighborhood; preimage | hằng địa phương; hàm chỉ thị; lân cận mở; tạo ảnh |
| later stage, later world; closed upward; loop (of a graph) | giai đoạn sau, thế giới sau; đóng lên trên, as in F7; khuyên |
| slice (cross-section of a proof over a point) | mặt cắt, to keep lát cắt for Dedekind cuts and sections |
| countable choice; choice function; external, internal axiom of choice | tiên đề chọn đếm được; hàm chọn; tiên đề chọn ngoại tại, nội tại |
| Diaconescu's theorem; split (quotient map); complement; distributivity | định lý Diaconescu; chẻ, as in đơn cấu chẻ of F6; phần bù; tính phân phối |
| indirect proof; correct (step of a proof); injections (of a sum) | chứng minh gián tiếp (F2 names the rule quy về vô lý); hợp lệ; phép nhúng |
| lex (functor); tensor product (of a presheaf and a functor) | khớp trái, as in G14; the chapter uses lex without a definition, so its first use in Section 7.8 adds "tức là bảo toàn các giới hạn hữu hạn"; tích tensor, as in the registry and F14 (tích tensor của các hàm tử) |
| cofiltered; filter (in a poset); the filtering conditions | đối lọc, after phạm trù lọc of F6; bộ lọc, as in F6 and G1; các điều kiện lọc, after hàm tử lọc |
| continuous functor; continuous flat functor; map of locales | hàm tử liên tục; hàm tử phẳng liên tục; ánh xạ locale, after topos locale |
| irreducible closed set; generic point; open point; closed point | tập đóng bất khả quy, as in G14; điểm tổng quát, as in G14, because the generic of F9 names a generic model or subobject and is another idea; điểm mở; điểm đóng |
| separate maps; separating class (of points); least rank | tách các ánh xạ; lớp tách, after tập tách; hạng nhỏ nhất |
| atom; without atoms (atomless); regular open set | nguyên tử, as in tôpô nguyên tử; không có nguyên tử; tập mở chính quy, after phần tử chính quy |
| defect; good pair; round (of the construction of a point); step; stage | chỗ khuyết, a plain phrase for an element that a finite covering family does not yet reach; cặp tốt; lượt, kept apart from vòng (loop) and chu trình (cycle); bước; giai đoạn, as above |
| realization (of a graph) | hiện thực, after hiện thực hình học of the registry; not hiện thực hóa, which Chapter 11 uses for realizers, and not thể hiện, which names a Lean instance in Chapters 4 and 5 |
| étale geometric morphism; local homeomorphism; map over $\mathcal{E}$; left $G$-torsor; trivial torsor | cấu xạ hình học étale; đồng phôi địa phương; ánh xạ trên $\mathcal{E}$; $G$-torsor trái; torsor tầm thường |
| conjugacy class; transposition; $3$-cycle | lớp liên hợp; phép chuyển vị; chu trình độ dài $3$, as in the registry (xích is a chain) |
| item (of a list); part (of a proposition) | phần, as in Chapters 1 to 6, so that mục stays for a Section and for a clause |
| edge point; vertex point; stalk point (at $x$) | điểm cạnh; điểm đỉnh; điểm thớ |
| essential image; terminal category; pushout | ảnh cốt yếu; phạm trù cuối; đối tích thớ, after tích thớ |
| span (two arrows with one source); conjugate (a transformation by an equivalence) | cặp mũi tên chung nguồn, a phrase and no term; hợp thành ở hai phía, a phrase, so that liên hợp stays for adjoints and for conjugacy |
| cofinite topology; Sierpiński space; singleton (set) | tôpô đối hữu hạn; không gian Sierpiński; tập một phần tử |
| operator (Lawvere-Tierney topology); local operator | toán tử, the alias in concepts/F.yaml; toán tử địa phương, in the notes of Chapter 8 |
| $j$-sheaf; dense for $j$; closed for $k$ | $j$-bó, after $G$-tập; trù mật đối với $j$; đóng đối với $k$ |
| dense truth value; universal closure; closure (of a subobject) | giá trị chân lý trù mật; bao đóng phổ dụng; bao đóng |
| geometric embedding; geometric surjection; subtopos (trivial, dense) | phép nhúng hình học, short phép nhúng, verb nhúng; phép toàn ánh hình học, short phép toàn ánh; topos con (tầm thường, trù mật) |
| factorization (of a geometric morphism) | phân tích, as for phân tích qua |
| injections (of a sum) in Chapter 8 | các ánh xạ vào các hạng tử, a phrase, because phép nhúng names the geometric embeddings in this chapter |
| regular hull; slit; slit disk | bao chính quy; khe; đĩa có khe |
| the operators “$u$ or” and “$u$ implies” | toán tử “$u$ hoặc”; toán tử “$u$ kéo theo” |
| inflationary (operator) | làm lớn mỗi vật con, a phrase |
| separated quotient; closed diagonal | thương tách; đường chéo đóng |
| complete graph; subterminal graph; sizes (of a graph) | đồ thị đầy đủ; đồ thị dưới cuối; kích thước |
| measure zero; swap (map) | độ đo không; phép đổi chỗ |
| proceedings (of a conference) | kỷ yếu hội nghị |
| Cohen poset; collapse poset | tập sắp thứ tự bộ phận Cohen; tập sắp thứ tự bộ phận làm sụp, as tập sắp thứ tự bộ phận in F10 (F9 keeps poset làm sụp bản số) |
| generic set (of the Cohen topos) | tập generic, after vật con generic |
| place (of a condition); domain (of a partial function); defined at | vị trí; miền xác định; xác định tại |
| countable chain condition; countable (finite sets count) | điều kiện xích đếm được, as in F9; đếm được |
| onto; into (of a map) | lên; vào, as in ánh xạ từ $A$ lên $B$ |
| decide (a statement); decide whether (in an exercise) | quyết định; xác định xem, so that quyết định stays for conditions |
| the two conditions of $\mathsf{ICH}$ in $\mathsf{Set}$; dense condition (a requirement) | tính chất; yêu cầu trù mật, so that điều kiện stays for forcing conditions |
| strictly between; keeps apart | nằm thực sự giữa; giữ khác nhau |
| constant type; sentence; sequent | kiểu hằng; câu; dãy suy diễn |
| externally; internally (seen from) | nhìn từ bên ngoài; nhìn từ bên trong |
| filled node; hollow node; grey node | nút tô đặc; nút để trống; nút xám |
| bit mask; cell | mặt nạ bit; ô |
| item 1 after (a theorem) | phần 1 của danh sách sau, a phrase |
| $\sigma$-closed; collapse (verb) | $\sigma$-đóng; làm sụp, after topos làm sụp |
| directed poset; transition map | tập sắp thứ tự bộ phận định hướng, after tập định hướng; ánh xạ chuyển tiếp |
| pairing (of maps); quotient poset | phép ghép cặp; tập sắp thứ tự bộ phận thương |
| map of Heyting algebras; Heyting identity | đồng cấu đại số Heyting, after đồng cấu đại số Boole; đẳng thức Heyting |
| numeral | hạng thức số, after hạng thức (term) |
| ultraproduct; proper (filter) | siêu tích, as in A14 and F8; thực sự, as lọc thực sự |
| Tarski reading; sort (of a language); full subcategory | cách đọc Tarski; loại; phạm trù con đầy |
| forcing (the method); iterated forcing; Boolean-valued model | phương pháp forcing; forcing lặp; mô hình giá trị Boole, as in F9, while cưỡng bức stays for the verb and the relation |
| independent of; dictionary (a table) | độc lập với; bảng đối chiếu |
| set with an endomap; reverse inclusion; definable | tập có một ánh xạ vào chính nó, a phrase; phép bao hàm ngược; định nghĩa được |
| measurable (set of reals) | đo được |
| signature; many-sorted; function symbol; relation symbol; constant | bộ ký hiệu (signature), the list of symbols of a language, kept apart from ngôn ngữ (language); nhiều loại, after loại (sort); ký hiệu hàm; ký hiệu quan hệ; hằng |
| $\Sigma$-structure; substructure; homomorphism (of structures); carrier | $\Sigma$-cấu trúc; cấu trúc con; đồng cấu, as for groups and rings; tập nền, as above |
| atomic formula; regular formula; coherent formula; join (of formulas); meet | công thức nguyên tử, after nguyên tử above; công thức chính quy; công thức mạch lạc, after lý thuyết mạch lạc; phép hợp; phép giao, as for the joins and meets of a frame |
| fragment (of logic); provably equivalent; regular normal form | mảnh, a plain word for a part of a logic; tương đương chứng minh được, after chứng minh được; dạng chuẩn tắc chính quy, after dạng chuẩn tắc of F7 |
| geometric sequent; premise; rule with a double line | dãy suy diễn hình học, after dãy suy diễn; tiền đề, as in F7; quy tắc có vạch kép, a phrase for a rule that reads both ways |
| distributive law; Frobenius law; cut rule | luật phân phối; luật Frobenius; quy tắc cắt, after phép cắt above |
| well-founded tree; infinite branching; finite branching | cây có cơ sở (well-founded), after đệ quy có cơ sở of F7; F13 has cây bị chặn dưới tốt for bar induction, which reads as an order word; phân nhánh vô hạn; phân nhánh hữu hạn |
| total (arrow); single-valued (arrow); inclusion (of a subobject) | toàn phần and đơn trị, as for relations above; phép bao hàm, after phép bao hàm ngược above |
| directed union; complete linear order; torsion group; onto map | hợp định hướng, after tập định hướng; thứ tự tuyến tính đầy đủ; nhóm xoắn, as in A6; ánh xạ lên, as in Chapter 9 |
| algebraic theory; free model; congruence; finitely presented model; presentation | lý thuyết đại số; mô hình tự do; quan hệ tương đẳng; mô hình có trình bày hữu hạn, after vành có trình bày hữu hạn above; phép trình bày |
| coherence laws; consistent (theory); classify | luật nhất quán, kept apart from mạch lạc (coherent); phi mâu thuẫn, as in F7; phân loại, after topos phân loại |
| generic object; proposition letter; decidable object; inequality relation $\#$ | vật generic, after mô hình generic; chữ mệnh đề, kept apart from biến (variable); vật quyết định được; quan hệ khác nhau, read $x \# y$ as “$x$ khác $y$” |
| partial matching; irreflexive; injective tuple; stabilizer | phép ghép cặp bộ phận, after phép ghép cặp above; không phản xạ; bộ đơn ánh; nhóm con ổn định, as in Chapter 3 |
| germ; maximal ideal; strictly increasing; dense order without ends | mầm, after mầm hàm of G4; iđêan cực đại; tăng ngặt; thứ tự trù mật không có đầu mút, after đầu mút above |
| König's lemma; Barr's theorem; Sierpiński topos; topological groupoid; ringed topos | bổ đề König; định lý Barr; topos Sierpiński, after không gian Sierpiński; grupoit tôpô, after grupoit of F6; topos có vành, and topos có vành là vành địa phương for a topos ringed in local rings |
| existential closure; trichotomy; antisymmetry | bao đóng tồn tại; tính tam phân; tính phản đối xứng, as in G4 |
| realizability (Chapter 11 title) | tính hiện thực hóa được, the registry form of F13 |
| tracker; tracked by $t$ | phần tử theo dõi; với phần tử theo dõi $t$, after ánh xạ có phần tử theo dõi |
| Kleene equality; application; abstraction | đẳng thức Kleene; phép áp dụng; phép trừu tượng hóa |
| closed expression; normal order; to reduce | biểu thức đóng; thứ tự chuẩn tắc, after dạng chuẩn tắc; rút gọn |
| case construction; lazy; swap | phép phân trường hợp; lười; phép đổi chỗ |
| fixed point element; recursion element | phần tử điểm bất động; phần tử đệ quy, after tổ hợp tử điểm bất động |
| theorem on parameters; Cantor code | định lý tham số, the s-m-n theorem; mã Cantor |
| recursively inseparable | không tách được bằng tập quyết định được, a phrase |
| uniformity; uniform order; generic predicate | tính đều; thứ tự đều; vị từ generic, after vật con generic |
| reindexing (of predicates) | phép đổi chỉ số |
| $\neg\neg$-separated; $\neg\neg$-sheaf | tách đối với $\neg\neg$; bó đối với $\neg\neg$, after tiền bó tách |
| decider; tag; witness | phần tử quyết định; nhãn; nhân chứng |
| test machine; test (Lean test code); listing (Chapter 12) | máy thử nghiệm; đoạn mã thử; đoạn mã |
| compile; import; search (our search of Mathlib) | biên dịch; nhập; phép tìm kiếm |
| in Mathlib; in part; not found (status of a theorem) | có trong Mathlib; một phần; không tìm thấy. One form each, in the text, the table and the figure |
| presieve; compatible family (Mathlib, on a presieve) | tiền sàng, after sàng; họ tương hợp, kept apart from họ tương thích (matching family) |
| fork (cone of two parallel maps); docstring | nĩa; chuỗi tài liệu. No firm source: the first use in the volume has the English word |
| top element (of a lattice); instance (of a lemma or a general notion) | phần tử lớn nhất; trường hợp riêng, so that thể hiện stays the Lean instance |
| universe level; universe levels of a site | cấp vũ trụ; các cấp vũ trụ của site, as in F6 Chapter 13 and concepts/F.yaml |
| continuous; cocontinuous (cover-lifting); cover-preserving (functors of sites) | liên tục; đối liên tục (nâng phủ); bảo toàn phủ. Four words for four ideas |
| conservative family of points; jointly reflect isomorphisms | họ điểm bảo thủ, no firm source, the first use has the English word; đồng thời phản ánh đẳng cấu, after toàn cấu đồng thời and phản ánh đẳng cấu |
| fiber of a point (`Point.fiber`); stalk at a point | thớ của điểm; thớ của bó (thớ của tiền bó) tại điểm, after the row stalk; fibre of a map |
| initial functor; small initial subcategory; essentially small | hàm tử đầu, after vật đầu; phạm trù con đầu nhỏ; nhỏ cốt yếu, after ảnh cốt yếu |
| representably flat; pushforward of a sieve | phẳng theo biểu diễn; phép đẩy tới, the pair of phép kéo lùi |
| multiequalizer; reflector; cartesian monoidal structure; function object | bộ đa cân bằng, after bộ cân bằng; hàm tử phản xạ, as in the registry; cấu trúc monoidal Descartes; vật hàm |
| bicategory; specializes (points of a space) | song phạm trù, after song phạm trù abel; đặc biệt hóa thành |
| preprint; refereed; proposal | bản tiền ấn phẩm; được bình duyệt; đề xuất |
| file header; copyright lines | phần đầu tệp; các dòng bản quyền |
| pyknotic set; liquid tensor experiment; hyperconnected quotient | tập pyknotic, the coined word stays; thí nghiệm tensor lỏng, after không gian vectơ lỏng; thương siêu liên thông. The last two have no firm source, and their first use has the English word |
| accent colour (in captions) | màu nhấn |

The concepts that F10 homes, by chapter:

| Ch. | English | Vietnamese |
|---|---|---|
| 1 | sieve; subobject classifier; object of truth values; power object | sàng; bộ phân loại vật con; vật các giá trị chân lý; vật tập lũy thừa |
| 1 | Heyting algebra; Heyting implication; subpresheaf; global element | đại số Heyting; phép kéo theo Heyting; tiền bó con; phần tử toàn cục |
| 2 | Grothendieck topology; site; covering sieve; basis for a Grothendieck topology | tôpô Grothendieck; site; sàng phủ; cơ sở của tôpô Grothendieck |
| 2 | matching family; separated presheaf; canonical topology; subcanonical topology | họ tương thích; tiền bó tách; tôpô chính tắc; tôpô dưới chính tắc |
| 2 | atomic topology; dense topology; frame (lattice); Zariski site | tôpô nguyên tử; tôpô trù mật; khung; site Zariski |
| 3 | plus construction; associated sheaf on a site; locally surjective map; closed sieve; subsheaf | phép dựng cộng; bó liên kết trên site; ánh xạ toàn ánh địa phương; sàng đóng; bó con |
| 3 | comparison lemma; dense subsite; Grothendieck topos; continuous G-set | bổ đề so sánh; site con trù mật; topos Grothendieck; G-tập liên tục |
| 4 | disjoint coproduct; kernel pair; internal equivalence relation; effective equivalence relation; effective epimorphism | đối tích rời; cặp hạt nhân; quan hệ tương đương nội tại; quan hệ tương đương hữu hiệu; toàn cấu hữu hiệu |
| 4 | generating set of objects; Giraud's theorem; localic topos; pretopos | tập sinh các vật; định lý Giraud; topos locale; tiền topos |
| 5 | elementary topos; singleton map; Beck-Chevalley condition; reflexive pair; slice topos; Boolean topos | topos sơ cấp; ánh xạ tập một phần tử; điều kiện Beck-Chevalley; cặp phản xạ; topos lát cắt; topos Boole |
| 5 | natural numbers object; well-pointed topos; logical functor; elementary theory of the category of sets; dependent product | vật số tự nhiên; topos có đủ phần tử toàn cục; hàm tử logic; lý thuyết sơ cấp của phạm trù các tập hợp; tích phụ thuộc |
| 6 | internal language of a topos; Kripke-Joyal semantics; formula in context; sequent in context | ngôn ngữ nội tại của topos; ngữ nghĩa Kripke-Joyal; công thức trong ngữ cảnh; dãy suy diễn trong ngữ cảnh |
| 6 | object of Dedekind real numbers; internal axiom of choice; external axiom of choice; Diaconescu's theorem on choice | vật các số thực Dedekind; tiên đề chọn nội tại; tiên đề chọn ngoại tại; định lý Diaconescu về tiên đề chọn |
| 7 | geometric morphism; inverse image functor; flat functor; filtering functor; morphism of sites | cấu xạ hình học; hàm tử ảnh ngược; hàm tử phẳng; hàm tử lọc; cấu xạ site |
| 7 | point of a topos; enough points; sober space; coherent site; Deligne's theorem on points; torsor in a topos; étale geometric morphism | điểm của topos; đủ điểm; không gian sober; site mạch lạc; định lý Deligne về điểm; torsor trong topos; cấu xạ hình học étale |
| 8 | Lawvere-Tierney topology; universal closure operator; dense subobject; closed subobject; subtopos | tôpô Lawvere-Tierney; toán tử bao đóng phổ dụng; vật con trù mật; vật con đóng; topos con |
| 8 | geometric embedding; geometric surjection; double negation topology; open subtopos; closed subtopos | phép nhúng hình học; phép toàn ánh hình học; tôpô phủ định kép; topos con mở; topos con đóng |
| 9 | Cohen topos; constant sheaf on a site; generic subobject; continuum hypothesis in a topos; filterquotient of a topos; collapse topos | topos Cohen; bó hằng trên site; vật con generic; giả thuyết continuum trong topos; thương của topos theo bộ lọc; topos làm sụp |
| 10 | object classifier; geometric formula; geometric theory; model in a topos; syntactic category; syntactic site | topos phân loại vật; công thức hình học; lý thuyết hình học; mô hình trong topos; phạm trù cú pháp; site cú pháp |
| 10 | classifying topos; generic model; coherent theory; Zariski topos; Morita equivalence of theories; Schanuel topos | topos phân loại; mô hình generic; lý thuyết mạch lạc; topos Zariski; tương đương Morita của các lý thuyết; topos Schanuel |
| 11 | partial combinatory algebra; combinatory completeness; Kleene's first algebra; graph model; realizer; assembly | đại số tổ hợp tử bộ phận; tính đầy đủ tổ hợp; đại số thứ nhất của Kleene; mô hình đồ thị; phần tử hiện thực hóa; assembly |
| 11 | modest set; partial equivalence relation; tripos; realizability topos; effective topos | tập khiêm tốn; quan hệ tương đương bộ phận; tripos; topos hiện thực hóa; topos hữu hiệu |
| 12 | sheaf with values in a category; universe levels of a site; cocontinuous functor of sites | bó nhận giá trị trong một phạm trù; các cấp vũ trụ của site; hàm tử đối liên tục giữa các site |

### 5.57 Convex geometry (G26)

These words were decided from the plan (docs/plan/90_g26.md) and compared with the registry and with the Vietnamese pages of C4, C7, N7, N20, G2, G3 and P8. They hold for the whole volume. The words of those volumes stay: bao lồi (convex hull), bao afin (affine hull), phần trong tương đối (relative interior), siêu phẳng tựa (supporting hyperplane), siêu phẳng tách (separating hyperplane), đa diện lồi (polytope), tập đa diện (polyhedron), mặt tối đa (facet), nón pháp tuyến (normal cone), điểm lộ (exposed point), điểm cực biên (extreme point), lồi ngặt (strictly convex), dưới gradient (subgradient), hàm tựa (support function), khoảng cách Hausdorff (Hausdorff distance), phép đối xứng hóa Steiner (Steiner symmetrization), vĩnh thức (permanent) and lõm loga (log-concave).

These words have no firm source and wait for a native reader (#2560): shelling, valuation on convex bodies, quermassintegral, zonotope, zonoid, permutahedron, body of constant width, difference body, scissors congruence, parallel body, volume product and centre point.

Words that need a choice:

| English | Vietnamese |
|---|---|
| convex body | vật thể lồi, as in P8. T2 and T8 say vật lồi; G26 does not use it |
| polytope; polyhedron; V-polytope; H-polytope | đa diện lồi; tập đa diện; V-đa diện; H-đa diện |
| face; exposed face; facet; edge; vertex | mặt; mặt lộ; mặt tối đa; cạnh; đỉnh |
| cross-polytope | đa diện chữ thập, with the English word in brackets at the first place in a chapter. No earlier page of the series has a word for it |
| valuation (on convex bodies) | hàm định giá trên các vật thể lồi. The word định giá alone is for fields |
| sum of sets (Minkowski sum); dilate | tổng Minkowski; ảnh vị tự |
| width; mean width | bề rộng; bề rộng trung bình |
| volume; surface area; area | thể tích; diện tích mặt; diện tích |
| section; projection; shadow | thiết diện; hình chiếu; bóng |
| centroid; centre point; incentre | trọng tâm; điểm trung tâm; tâm mặt cầu nội tiếp |
| polar body; polar polytope | vật thể cực; đa diện cực |
| to shell; shelling; line shelling | bóc vỏ; thứ tự bóc vỏ; thứ tự bóc vỏ theo đường thẳng |
| simple; simplicial (polytope) | đơn; đơn hình (đa diện đơn; đa diện đơn hình) |
| interior points (a body with interior points) | điểm trong (vật thể có điểm trong) |
| stated; stated without proof | chỉ phát biểu; phát biểu không chứng minh |
| case of equality | trường hợp dấu bằng xảy ra |

Terms that the plan homes, by chapter.

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | simplex | đơn hình |
| 1 | Radon's theorem; Radon partition; Helly's theorem on convex sets | định lý Radon; phân hoạch Radon; định lý Helly về tập lồi |
| 1 | centre point; Jung's theorem; Kirchberger's theorem | điểm trung tâm; định lý Jung; định lý Kirchberger |
| 1 | Minkowski's theorem on extreme points; colourful Carathéodory theorem; Tverberg's theorem | định lý Minkowski về điểm cực biên; định lý Carathéodory tô màu; định lý Tverberg |
| 2 | convex body; support function of a convex body; sublinear function on ℝⁿ; Minkowski sum | vật thể lồi; hàm tựa của vật thể lồi; hàm dưới tuyến tính trên ℝⁿ; tổng Minkowski |
| 2 | width of a convex body; mean width; body of constant width; Blaschke selection theorem | bề rộng của vật thể lồi; bề rộng trung bình; vật thể có bề rộng không đổi; định lý chọn Blaschke |
| 2 | exposed point; exposed face; Straszewicz' theorem; Shapley-Folkman theorem | điểm lộ; mặt lộ; định lý Straszewicz; định lý Shapley-Folkman |
| 3 | V-polytope; H-polytope; Fourier-Motzkin elimination; polyhedral cone; polar polytope | V-đa diện; H-đa diện; phép khử Fourier-Motzkin; nón đa diện; đa diện cực |
| 3 | simple polytope; simplicial polytope; normal fan of a polytope; strongly isomorphic polytopes | đa diện đơn; đa diện đơn hình; quạt pháp tuyến của đa diện; các đa diện đẳng cấu mạnh |
| 3 | zonotope; permutahedron; Birkhoff polytope | zonotope; đa diện hoán vị; đa diện Birkhoff |
| 4 | face lattice of a polytope; f-vector; h-vector; shelling; line shelling | dàn các mặt của đa diện; f-vectơ; h-vectơ; thứ tự bóc vỏ; thứ tự bóc vỏ theo đường thẳng |
| 4 | Euler's relation for polytopes; Dehn-Sommerville relations; g-theorem; upper bound theorem for polytopes | hệ thức Euler cho đa diện; các hệ thức Dehn-Sommerville; g-định lý; định lý chặn trên cho đa diện |
| 4 | cyclic polytope; moment curve; Gale's evenness condition; graph of a polytope; Balinski's theorem | đa diện cyclic; đường cong mômen; điều kiện chẵn Gale; đồ thị của đa diện; định lý Balinski |
| 5 | Brunn's theorem on sections; Grünbaum's inequality; difference body | định lý Brunn về thiết diện; bất đẳng thức Grünbaum; vật thể hiệu |
| 5 | Rogers-Shephard inequality; Minkowski content | bất đẳng thức Rogers-Shephard; dung lượng Minkowski |
| 6 | mixed volume; mixed subdivision; mixed area measure; mixed discriminant | thể tích hỗn hợp; phân hoạch hỗn hợp; độ đo diện tích hỗn hợp; biệt thức hỗn hợp |
| 6 | Steiner polynomial; quermassintegral; intrinsic volume; parallel body | đa thức Steiner; tích phân quermass; thể tích nội tại; vật thể song song |
| 6 | Kubota's formula; Minkowski's first inequality | công thức Kubota; bất đẳng thức thứ nhất của Minkowski |
| 7 | Alexandrov-Fenchel inequality; quadratic form with one positive direction; log-concave sequence | bất đẳng thức Alexandrov-Fenchel; dạng toàn phương có một hướng dương; dãy lõm loga |
| 8 | surface area of a convex body; isoperimetric deficit; Bonnesen's inequality; Urysohn's inequality | diện tích mặt của vật thể lồi; độ hụt đẳng chu; bất đẳng thức Bonnesen; bất đẳng thức Urysohn |
| 8 | inradius; circumradius; Fraenkel asymmetry | bán kính nội tiếp; bán kính ngoại tiếp; độ bất đối xứng Fraenkel |
| 9 | John ellipsoid; John decomposition of the identity; Löwner ellipsoid; Banach-Mazur distance | ellipsoid John; phân tích John của ánh xạ đồng nhất; ellipsoid Löwner; khoảng cách Banach-Mazur |
| 9 | geometric Brascamp-Lieb inequality; volume ratio; reverse isoperimetric inequality | bất đẳng thức Brascamp-Lieb hình học; tỉ số thể tích; bất đẳng thức đẳng chu ngược |
| 10 | volume product; Santaló point; Blaschke-Santaló inequality | tích thể tích; điểm Santaló; bất đẳng thức Blaschke-Santaló |
| 10 | unconditional body; Hanner polytope; zonoid | vật thể không điều kiện; đa diện Hanner; zonoid |
| 11 | surface area measure; Minkowski problem; Minkowski's existence theorem; Blaschke sum; Kneser-Süss inequality | độ đo diện tích mặt; bài toán Minkowski; định lý tồn tại Minkowski; tổng Blaschke; bất đẳng thức Kneser-Süss |
| 11 | cosine transform; projection body; Alexandrov's projection theorem | biến đổi cosin; vật thể hình chiếu; định lý hình chiếu của Alexandrov |
| 12 | valuation on convex bodies; simple valuation; Groemer's extension theorem | hàm định giá trên các vật thể lồi; hàm định giá đơn; định lý mở rộng Groemer |
| 12 | scissors congruence; Dehn invariant; Klain's volume theorem; Hadwiger's characterization theorem | đồng dư cắt ghép; bất biến Dehn; định lý thể tích Klain; định lý đặc trưng Hadwiger |
| 12 | principal kinematic formula; Crofton's formula; Buffon's needle | công thức động học chính; công thức Crofton; bài toán cái kim Buffon |

### 5.58 Posets, lattices and matroids (D13)

These words were decided from the plan (docs/plan/95_d13.md) and compared with the registry and with the Vietnamese pages of D1, D2, D3, D7, D12, C7 and G26. They hold for the whole volume. The words of those volumes stay: tập sắp thứ tự (poset), xích (chain), phản xích (antichain), đoạn (interval of a poset), dàn (lattice), dàn Boole (Boolean lattice), dàn ước (divisor lattice), dàn phân hoạch (partition lattice), phân bậc (graded), đại số liên thuộc (incidence algebra), hàm zeta and hàm Möbius của tập sắp thứ tự (zeta function and Möbius function of a poset), tập dưới (down-set), tập trên (up-set), biểu đồ Hasse (Hasse diagram), cặp ghép ổn định (stable matching), đồ thị khoảng (interval graph), đa thức sắc độ (chromatic polynomial), cây khung (spanning tree), matroid đồ thị (graphic matroid), matroid phân hoạch (partition matroid), matroid đối ngẫu (dual matroid), minor (minor), hạng (rank), cơ sở (base), mạch (circuit), phép xóa (deletion) and phép co (contraction).

These words have no firm source and wait for a native reader (#2560): realizer, critical pair and alternating cycle of a poset, balanced pair, semimodular lattice, crosscut, shelling, EL-labelling, falling chain, dismantlable poset, broken circuit, bond lattice, supersolvable lattice, activity of a basis, nowhere-zero flow, beta invariant, Shi arrangement and parking function.

Words that need a choice:

| English | Vietnamese |
|---|---|
| width; height (of a poset) | độ rộng; chiều cao. Bề rộng is the width of a convex body in G26 |
| length (of a chain) | độ dài, the number of steps, as in D2. Chiều cao counts elements |
| to cover; cover relation; upper cover; lower cover | phủ; quan hệ phủ; phần tử phủ trên; phần tử phủ dưới, as in D2 |
| comparable; incomparable | so sánh được; không so sánh được, as in D2 |
| meet; join | giao, hội with the signs ∧ and ∨, said once to be cận dưới lớn nhất and cận trên nhỏ nhất |
| least element; greatest element; minimal; maximal | phần tử nhỏ nhất; phần tử lớn nhất; tối tiểu; tối đại |
| dimension (of a poset); dimension (of a flat) | số chiều của tập sắp thứ tự; số chiều |
| modular; semimodular (lattice) | dàn môđula; dàn nửa môđula, with the English word in brackets at the first use. Dưới môđun is submodular (C7), and dàn các môđun con is a lattice of submodules |
| distributive lattice | dàn phân phối, as in D4 |
| join-irreducible | bất khả quy đối với hội; D4 writes hợp, since its lattice is a lattice of sets |
| complement (in a lattice); complement (of a set) | phần bù trong dàn; phần bù |
| closure; closed set; closure system | bao đóng; tập đóng; hệ tập đóng |
| atom; coatom; atomistic lattice | nguyên tử; đối nguyên tử; dàn nguyên tử |
| flat (of a matroid); flat (of an arrangement) | phẳng, as a noun: một phẳng của matroid, with the English word at the first use; không gian giao |
| hyperplane (of a matroid); hyperplane (of a space) | siêu phẳng của matroid; siêu phẳng |
| loop; parallel elements | phần tử khuyên, as in C7; các phần tử song song |
| circuit; cycle (of a graph) | mạch; chu trình |
| rank function; corank; nullity | hàm hạng; đối hạng; số khuyết |
| uniform; transversal; simple (matroid) | matroid đều; matroid hoành; matroid đơn |
| representable; binary; regular (matroid) | biểu diễn được; nhị phân; chính quy |
| bond; bridge (of a graph) | lát cắt tối tiểu; cầu |
| plane graph; planar graph; plane dual | đồ thị phẳng đã vẽ; đồ thị phẳng; đối ngẫu phẳng |
| activity; internally active; externally active | độ hoạt động; hoạt động trong; hoạt động ngoài |
| flow (with values in a group); flow (in a network) | luồng, with the group in the sentence; luồng trong mạng |
| arrangement; central; essential | sắp xếp siêu phẳng; tâm; cốt yếu |
| general position | vị trí tổng quát, as in D7 |
| region; bounded region; face (of an arrangement) | miền; miền bị chặn; mặt |
| face; facet (of a complex) | mặt; mặt tối đa, as in C7 |
| order-preserving; strict | bảo toàn thứ tự; ngặt |
| "stated"; "open" | "chỉ phát biểu"; "còn mở" with the date |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | width; height; chain partition | độ rộng của tập sắp thứ tự; chiều cao của tập sắp thứ tự; phân hoạch thành xích |
| 1 | Mirsky's theorem; Dilworth's theorem; Greene-Kleitman theorem | định lý Mirsky; định lý Dilworth; định lý Greene-Kleitman |
| 1 | lattice of maximum antichains; comparability graph | dàn các phản xích cực đại; đồ thị so sánh |
| 2 | linear extension; ordinal sum of posets; order polynomial | mở rộng tuyến tính; tổng thứ tự; đa thức thứ tự |
| 2 | balance constant; balanced pair; 1/3-2/3 conjecture | hằng số cân bằng; cặp cân bằng; giả thuyết 1/3-2/3 |
| 3 | dimension of a poset; realizer; standard example | số chiều của tập sắp thứ tự; bộ hiện thực; ví dụ chuẩn |
| 3 | critical pair; alternating cycle; Hiraguchi's theorem; interval order | cặp tới hạn; chu trình xen kẽ; định lý Hiraguchi; thứ tự khoảng |
| 4 | sublattice; lattice homomorphism; closure system | dàn con; đồng cấu dàn; hệ tập đóng |
| 4 | modular lattice; distributive lattice; semimodular lattice | dàn môđula; dàn phân phối; dàn nửa môđula |
| 4 | join-irreducible element; complement in a lattice; atomistic lattice | phần tử bất khả quy đối với hội; phần bù trong dàn; dàn nguyên tử |
| 5 | lattice of down-sets; Birkhoff's representation theorem; zeta polynomial | dàn các tập dưới; định lý biểu diễn Birkhoff; đa thức zeta |
| 6 | Möbius algebra; Weisner's theorem; Crapo's complementation theorem | đại số Möbius; định lý Weisner; định lý phần bù của Crapo |
| 6 | crosscut; crosscut theorem | nhát cắt ngang; định lý nhát cắt ngang |
| 7 | order complex; reduced Euler characteristic; face poset | phức thứ tự; đặc trưng Euler rút gọn; tập sắp thứ tự các mặt |
| 7 | dismantlable poset; shellable complex; shelling | tập sắp thứ tự tháo dỡ được; phức bóc vỏ được; thứ tự bóc vỏ |
| 7 | EL-labelling; falling chain | cách gán nhãn EL; xích giảm |
| 8 | closure; flat; hyperplane; loop (in a matroid) | bao đóng trong matroid; phẳng của matroid; siêu phẳng của matroid; phần tử khuyên |
| 8 | simple matroid; uniform matroid; transversal matroid; fundamental circuit | matroid đơn; matroid đều; matroid hoành; mạch cơ bản |
| 8 | Fano matroid; Vámos matroid | matroid Fano; matroid Vámos |
| 9 | lattice of flats; geometric lattice; bond lattice | dàn các phẳng; dàn hình học; dàn lát cắt |
| 9 | characteristic polynomial of a matroid; Whitney numbers | đa thức đặc trưng của matroid; các số Whitney |
| 9 | broken circuit; modular flat; supersolvable lattice | mạch khuyết; phẳng môđula; dàn siêu giải được |
| 10 | cographic matroid; connected matroid; direct sum of matroids | matroid đối đồ thị; matroid liên thông; tổng trực tiếp của các matroid |
| 10 | representable, binary and regular matroid; excluded minor; Ingleton's inequality | matroid biểu diễn được, nhị phân, chính quy; minor cấm; bất đẳng thức Ingleton |
| 11 | Tutte polynomial; rank generating polynomial; Tutte-Grothendieck invariant | đa thức Tutte; đa thức sinh theo hạng; bất biến Tutte-Grothendieck |
| 11 | activity of a basis; flow polynomial; nowhere-zero flow | độ hoạt động của cơ sở; đa thức luồng; luồng khác không khắp nơi |
| 12 | hyperplane arrangement; central; essential; in general position | sắp xếp siêu phẳng; sắp xếp tâm; sắp xếp cốt yếu; sắp xếp ở vị trí tổng quát |
| 12 | intersection poset; characteristic polynomial of an arrangement | tập sắp thứ tự các giao; đa thức đặc trưng của sắp xếp |
| 12 | deletion and restriction; finite field method | xóa và hạn chế; phương pháp trường hữu hạn |
| 12 | graphical, braid, Shi and Catalan arrangement | sắp xếp của đồ thị, sắp xếp bện, sắp xếp Shi, sắp xếp Catalan |
| 13 | region; bounded region; face of an arrangement; Zaslavsky's theorem | miền; miền bị chặn; mặt của sắp xếp; định lý Zaslavsky |
| 13 | beta invariant; parking function | bất biến beta; hàm đỗ xe |

### 5.59 Randomized algorithms (D15)

These words were decided from the plan (docs/plan/96_d15.md) and compared with the registry and with the Vietnamese pages of P1, P3, P4, D3, D4, D12, D14, C5, C7 and C9. They hold for the whole volume. The words of those volumes stay: xích Markov (Markov chain), thời gian trộn (mixing time), phân phối dừng (stationary distribution), phép ghép cặp (coupling), khe phổ (spectral gap), độ dẫn (conductance), thời gian chạm (hitting time), bước ngẫu nhiên (random walk), bước đi lười (lazy walk), khoảng cách biến phân toàn phần (total variation distance), thời điểm dừng (stopping time), cận Chernoff (Chernoff bound), bổ đề địa phương Lovász (Lovász local lemma), hàm băm (hash function), bảng băm (hash table), địa chỉ mở (open addressing), dấu vân tay (fingerprint), vĩnh thức (permanent), sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ (FPRAS), lấy mẫu (sampling), tự quy dẫn xuống dưới (downward self-reducible), lát cắt nhỏ nhất (minimum cut), phép co cạnh (edge contraction), phép chiếu ngẫu nhiên (random projection), bản phác thảo (sketch), láng giềng gần nhất (nearest neighbour), cặp ghép (matching), cặp ghép hoàn hảo (perfect matching), mạng điện (electrical network), điện trở (resistance), ma trận Laplace (Laplacian matrix), hàm điều hòa (harmonic function), bộ lấy mẫu loại bỏ (rejection sampler), bổ đề Johnson-Lindenstrauss (Johnson-Lindenstrauss lemma), phép kiểm tra Freivalds (Freivalds test) and bổ đề Schwartz-Zippel (Schwartz-Zippel lemma).

These words have no firm source and wait for a native reader (#2560): hardcore model, Glauber dynamics, canonical path, congestion, cuckoo hashing, cuckoo graph, Bloom filter, coupon collector, heavy hitter, loop-erased random walk, cycle popping, entropy compression, partial rejection sampling, sink-free orientation, coupling from the past, monomer-dimer model, hole weight, annealing schedule, lollipop graph, layered induction and the power of two choices.

Words that need a choice:

| English | Vietnamese |
|---|---|
| Las Vegas algorithm; Monte Carlo algorithm | thuật toán Las Vegas; thuật toán Monte Carlo, with the names in Latin letters |
| one-sided error; two-sided error | sai số một phía; sai số hai phía |
| amplification (by repetition) | khuếch đại bằng lặp lại. Phép khuếch đại khoảng cách is the gap amplification of D14, which is another thing |
| balls into bins; ball; bin | bỏ bi vào hộp; bi; hộp |
| maximum load | tải lớn nhất, said once to be the largest number of balls in one bin |
| universal; strongly universal (family of hash functions) | phổ quát; phổ quát mạnh, with the English word at the first use |
| pairwise independent; k-wise independent | độc lập từng đôi; độc lập k-bộ |
| perfect hashing | băm hoàn hảo |
| false positive | dương tính giả |
| false negative; counting filter; fingerprint (of a key) | âm tính giả; bộ lọc đếm; dấu vân tay |
| cell; slot (of a second-level table) | ô; ngăn |
| rehash; placement; push out (of a cell) | băm lại; lần đặt; đẩy ra |
| witness (of a failure); theta graph; dumbbell | đồ thị chứng kiến; đồ thị theta; đồ thị quả tạ |
| stash; funnel hashing | kho phụ; băm phễu, with the English word at the first use |
| excess (of a cuckoo graph) | độ dư |
| full run (in linear probing) | đoạn đầy |
| identity testing | kiểm tra đồng nhất thức |
| Freivalds test; Miller-Rabin test, primality test | phép kiểm tra Freivalds; phép thử Miller-Rabin, phép thử nguyên tố, as in T. Phép thử is also a test in Go |
| zero; not zero (answers of an identity test); zero polynomial | bằng không; khác không; đa thức không (in a yes/no question: bằng $0$, khác $0$, đa thức $0$) |
| arithmetic circuit; gate; size | mạch số học; cổng; cỡ |
| deterministic protocol; cost; private coins | giao thức tất định; chi phí; đồng xu riêng, next to đồng xu công khai of D14 |
| fooling set; rectangle (of a protocol) | tập đánh lừa; hình chữ nhật |
| least weight; threshold; ambiguous (element); tie | trọng số nhỏ nhất; ngưỡng; nhập nhằng; hòa |
| quasi-NC | quasi-NC, as in English |
| isolation lemma | bổ đề cô lập |
| cover time; commute time | thời gian phủ, as in P8; thời gian khứ hồi |
| effective resistance | điện trở hiệu dụng. Điện trở tương đương is the word of school physics for the same number, and the text says once that the two agree |
| stream; streaming algorithm; frequency moment | luồng dữ liệu at first use in a chapter, then luồng; thuật toán luồng dữ liệu; mômen tần số |
| median trick | mẹo trung vị |
| dimension reduction | giảm số chiều |
| locality-sensitive hashing | băm nhạy địa phương |
| hardcore model | mô hình hạt cứng. Lõi cứng is the hard-core bit of C9, so it is not used here |
| Ising model | mô hình Ising, as in the pages that name it |
| path coupling; monotone coupling | ghép cặp theo đường; ghép cặp đơn điệu |
| uniqueness threshold | ngưỡng tính duy nhất, as in the concept file |
| almost uniform sampler | bộ lấy mẫu gần đều |
| canonical path; congestion | đường chính tắc; độ tắc nghẽn |
| Dirichlet form (of a chain) | dạng Dirichlet của xích. Dạng Dirichlet of a boundary problem is another form, and the text says once which one it uses |
| activity (of an edge, λ) | hoạt độ. Độ hoạt động is the activity of a basis in D13, which is another thing |
| hole (of a near-perfect matching) | lỗ |
| annealing | ủ, as in simulated annealing (mô phỏng ủ) |
| "stated"; "open" | "chỉ phát biểu"; "còn mở" with the date |
| walker; to cross (an edge) | người đi bộ, as in P1; đi qua |
| flow; unit flow; unit current flow | luồng, as in D4; luồng đơn vị; dòng điện đơn vị |
| voltage (a function on the vertices); law of Ohm; node law | điện thế, with độ sụt điện thế for the drop between two vertices; định luật Ohm; định luật nút |
| resistor and resistance; conductance (of an edge of a network); pole; battery | điện trở; độ dẫn; cực; bộ pin |
| divergence of a flow; energy of a flow | độ phân kỳ; năng lượng của luồng |
| Green function | hàm Green |
| cut edge; junction and far end (of the lollipop) | cầu, said once to be an edge whose removal splits the graph; chỗ nối; đầu xa |
| loop-erasure (the path); to erase a loop | đường xóa vòng; xóa vòng |
| stack (of arrows); to pop (a cycle); coloured cycle; visible | chồng; bóc; chu trình có màu; đang hiện, and làm hiện ra for "shows" |
| rooted tree: parent; out-edge; branch; first-entrance tree | cha; cạnh ra; nhánh; cây vào lần đầu |
| round; move (of the walk on assignments) | lượt; nước đi |
| edge expansion; uniform spanning tree; spanning forest | độ giãn nở cạnh; cây khung phân phối đều; rừng khung |
| sketch; copy of a sketch; occurrence of an item | bản phác thảo; bản sao; lần xuất hiện, and lần đến for an arrival |
| plain stream; stream of updates; update; item | luồng đơn giản; luồng cập nhật; lần cập nhật; phần tử |
| cash register model; turnstile model | mô hình máy tính tiền; mô hình cửa xoay |
| frequency vector; count; counter | vectơ tần số; số đếm; bộ đếm |
| state; step map; output map; continuation | trạng thái; ánh xạ bước; ánh xạ đầu ra; phần nối tiếp |
| point query; row; cell; width and depth (of a Count-Min table) | truy vấn điểm; hàng; ô; chiều rộng và độ sâu |
| majority item; majority vote; candidate; decrement step | phần tử đa số; phép bỏ phiếu đa số; ứng viên; bước giảm |
| $k$ minimum values sketch; fully random hash | bản phác thảo $k$ giá trị nhỏ nhất; hàm băm ngẫu nhiên hoàn toàn |
| approximate counting; register; base (of a counter) | đếm gần đúng; thanh ghi; cơ số |
| report (of an algorithm); within a factor $c$ | giá trị báo, and báo for the verb; trong phạm vi thừa số $c$ |
| sampling rate; buffer; halving; heads | tỉ lệ lấy mẫu; bộ đệm; lần giảm một nửa; ngửa |
| pass (over a stream); high moments; communication (of two players) | lượt đọc; mômen bậc cao; truyền thông |
| bucket; collision probability; to glue ($k$ hash functions) | thùng, as in D12; xác suất xung đột; ghép |
| $(r, cr, p_1, p_2)$-sensitive family; exponent $\rho$ (of a family) | họ nhạy $(r, cr, p_1, p_2)$; số mũ |
| hash evaluation; bucket lookup; distance computation; full search | lần tính giá trị băm; lần tra cứu thùng; phép tính khoảng cách; phép tìm kiếm toàn bộ |
| near point; far point; query point; the answer "none" | điểm gần; điểm xa; điểm truy vấn; câu trả lời “không có” |
| polarization; parallelogram law | đẳng thức phân cực (as in A2); đẳng thức hình bình hành, as in A1 |
| standard normal number; matrix of signs; spread out (vector) | số chuẩn tắc, as in C5; ma trận dấu; trải đều |
| word of bits; Hamming space; Jaccard distance; near copy (of a document) | từ bit; không gian Hamming; khoảng cách Jaccard; bản gần giống |
| fast Johnson-Lindenstrauss transform; Walsh-Hadamard matrix; sparse matrix | phép biến đổi Johnson-Lindenstrauss nhanh; ma trận Walsh-Hadamard; ma trận thưa |
| data-independent family; data-dependent hashing | họ không phụ thuộc dữ liệu; phép băm phụ thuộc dữ liệu |
| tuple (of indices); term by term; $95\%$ interval | bộ chỉ số; từng số hạng; khoảng tin cậy $95\%$ |
| hollow point; shaded (bucket, sector) | chấm rỗng; được tô bóng |
| clause (of a formula); satisfiable; record (of a run) | mệnh đề tuyển, as in D4; thỏa được; bản ghi |
| code word; incompressible (string); injective encoding | từ mã; không nén được, as in F5; cách mã hóa đơn ánh |
| call; root call; return (of a call); top level (of a procedure) | lần gọi; lần gọi gốc; lần trả về; mức ngoài cùng |
| instance (of the local lemma); slack (in a condition) | thể hiện, as in the concept thể hiện cực biên; khoảng dư |
| Shearer's numbers; Shearer's lemma; independence polynomial | các số của Shearer; bổ đề Shearer; đa thức độc lập |
| sink; sink popping; pop; visible (cycle) | đỉnh hút; bóc đỉnh hút; lần bóc; đang hiện, as in Chapter 5 |
| plain rejection sampling; exact sampling; history (of a run) | lấy mẫu loại bỏ thông thường; lấy mẫu chính xác; lịch sử |
| square (a word $xx$); suffix; word without squares | bình phương; hậu tố; từ không chứa bình phương |
| acyclic edge colouring; to uncolour (an edge); occupied (vertex) | cách tô màu cạnh không chu trình; xóa màu; bị chiếm |
| ratio (of a geometric series) | công bội |
| winding number (of a colouring of a cycle); closed class; frozen (colouring) | số vòng quấn, as in F11; lớp đóng; bị đóng băng |
| propose; proposal (matrix); accept, reject (a move) | đề xuất; ma trận đề xuất; chấp nhận, từ chối |
| site; spin; heat bath; inverse temperature | vị trí; spin; bể nhiệt; nghịch đảo nhiệt độ |
| blocked (vertex); empty (vertex); heads, tails (of a coin) | bị chặn; trống; ngửa, sấp |
| path metric; Hamming distance; glued coupling; marginal | mêtric đường đi, as in N3; khoảng cách Hamming; phép ghép cặp được dán; phân phối biên |
| bottleneck; bottleneck bound; flow $Q(A, B)$ | chỗ thắt cổ chai; cận theo chỗ thắt cổ chai; luồng $Q(A, B)$ |
| random map; top copy, bottom copy; round (of coupling from the past) | ánh xạ ngẫu nhiên; bản sao trên, bản sao dưới; lượt |
| least element, greatest element; antisymmetry | phần tử nhỏ nhất, phần tử lớn nhất; tính phản xứng |
| limit law (on an infinite tree); statistical physics; antiferromagnetic Ising model | phân phối giới hạn; vật lý thống kê; mô hình Ising phản sắt từ |
| spectral independence; high-dimensional expanders; random cluster model; critical temperature | tính độc lập phổ; phức giãn nở nhiều chiều; mô hình cụm ngẫu nhiên; nhiệt độ tới hạn |
| hard discs; geometric drift | đĩa tròn cứng; độ trôi hình học, as in P4 |
| chi-squared statistic; degrees of freedom | thống kê khi bình phương; bậc tự do |
| clock that rings at the rate $1$; to avoid a colour (children of a vertex) | đồng hồ reo với cường độ $1$; tránh một màu |
| tolerance (of a sampler); relative variance | dung sai, as in the numerical chapters; phương sai tương đối |
| clause (of a formula in disjunctive normal form) | mệnh đề hội. Mệnh đề tuyển stays the clause of a formula in conjunctive normal form; D14 calls the same thing a term (số hạng) |
| tree of self-reducibility; downward self-reducibility | cây tự quy dẫn; tính tự quy dẫn xuống dưới |
| trial; hit; miss; first pair (of the estimator of Karp and Luby) | lần thử; lần trúng, as in D14; lần trượt; cặp đầu tiên |
| envelope (of a rejection step); rate of acceptance | hàm bao; tỉ lệ chấp nhận |
| test of membership (for a set or a convex body); ball walk | phép kiểm tra thuộc tập; bước đi hình cầu |
| contingency table; margins (of a table) | bảng có tổng biên cho trước, as in D6; tổng biên |
| route; load (of a directed edge or a transition); narrow pass; goods; capacity (of an edge) | lộ trình; tải; lối đi hẹp; hàng hóa; sức chứa |
| directed edge; transition (of a chain); to route; length (of a path) | cạnh có hướng; bước chuyển; định lộ trình; độ dài |
| down move; up move; slide; slide on a cycle | nước đi xuống; nước đi lên, as in Chapter 9; nước đi trượt; nước đi trượt trên một chu trình |
| to unwind (a component); name (of a path state); to decode, decoder | tháo; tên; giải mã, bộ giải mã |
| start (of a canonical path); $M$-path; reachable; induction downwards | điểm đầu; đường-$M$; đạt tới được; quy nạp đi xuống |
| log-concavity; log-concave polynomial | tính lõm lôgarit; đa thức lõm lôgarit. The audit also has log-lõm and lõm loga elsewhere; this volume writes lôgarit |
| dense, sparse (graph); hexagon; bias; schedule of activities; alternating function | dày, thưa; hình lục giác; độ chệch; lịch trình hoạt độ; hàm đan dấu |
| absolute spectral gap; lazy version; laziness; heat-bath form; biadjacency matrix | khe phổ tuyệt đối, as in P4; phiên bản lười; tính lười; dạng bể nhiệt; ma trận kề hai phía |
| common bases (of two matroids); independence oracle; switch chain; exchange chain (on spanning trees); bases graph; uniform matroid | các cơ sở chung; lời sấm về tính độc lập; xích hoán đổi; xích trao đổi; đồ thị các cơ sở; matroid đều |
| common integer bases; capacity (of a polymatroid); curvature; local-to-global method; grid graph | các cơ sở nguyên chung; dung lượng; độ cong; phương pháp từ cục bộ đến toàn cục; đồ thị lưới |
| octahedron; point mass; monomer, dimer; similar (matrices); boundary problem | hình bát diện; khối lượng điểm; monome, đime; đồng dạng; bài toán biên |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | Las Vegas algorithm; Monte Carlo algorithm; amplification by repetition | thuật toán Las Vegas; thuật toán Monte Carlo; khuếch đại bằng lặp lại |
| 1 | contraction algorithm; near-minimum cut; Karger-Stein algorithm | thuật toán co cạnh; lát cắt gần nhỏ nhất; thuật toán Karger-Stein |
| 2 | balls into bins; maximum load; multiplicative Chernoff bound | mô hình bỏ bi vào hộp; tải lớn nhất; cận Chernoff dạng nhân |
| 2 | median trick; Poisson approximation for balls and bins | mẹo trung vị; xấp xỉ Poisson cho bi và hộp |
| 2 | power of two choices; layered induction | sức mạnh của hai lựa chọn; quy nạp theo tầng |
| 3 | strongly universal hashing; perfect hashing; FKS perfect hashing | băm phổ quát mạnh; băm hoàn hảo; băm hoàn hảo FKS |
| 3 | cuckoo graph; cuckoo hashing; Bloom filter | đồ thị chim cu; băm chim cu; bộ lọc Bloom |
| 4 | Freivalds' algorithm; fingerprinting for equality | thuật toán Freivalds; dấu vân tay kiểm tra tính bằng nhau |
| 4 | Edmonds matrix; isolation lemma; RNC matching algorithm | ma trận Edmonds; bổ đề cô lập; thuật toán RNC tìm cặp ghép |
| 5 | cover time; electrical network; effective resistance | thời gian phủ; mạng điện; điện trở hiệu dụng |
| 5 | Thomson's principle; Rayleigh monotonicity; commute time | nguyên lý Thomson; tính đơn điệu Rayleigh; thời gian khứ hồi |
| 5 | Matthews bound; lollipop graph; Schöning's algorithm | cận Matthews; đồ thị kẹo mút; thuật toán Schöning |
| 5 | Aldous-Broder algorithm; loop-erased random walk; Wilson's algorithm | thuật toán Aldous-Broder; bước ngẫu nhiên xóa vòng; thuật toán Wilson |
| 6 | streaming model; frequency moment; AMS sketch | mô hình luồng dữ liệu; mômen tần số; bản phác thảo AMS |
| 6 | Count-Min sketch; Count Sketch; heavy hitter | bản phác thảo Count-Min; Count Sketch; phần tử xuất hiện nhiều |
| 6 | Misra-Gries summary; distinct elements estimator; Morris counter | bản tóm tắt Misra-Gries; bộ ước lượng số phần tử phân biệt; bộ đếm Morris |
| 7 | approximate near neighbour; locality-sensitive hashing; bit sampling | láng giềng gần xấp xỉ; băm nhạy địa phương; lấy mẫu bit |
| 7 | Jaccard similarity; MinHash; SimHash | độ tương đồng Jaccard; MinHash; SimHash |
| 8 | entropy compression; extremal instance of the local lemma | nén entropy; thể hiện cực biên của bổ đề địa phương |
| 8 | partial rejection sampling; sink-free orientation | lấy mẫu loại bỏ từng phần; định hướng không có đỉnh hút |
| 9 | Metropolis chain; Glauber dynamics; hardcore model; Ising model | xích Metropolis; động lực học Glauber; mô hình hạt cứng; mô hình Ising |
| 9 | path coupling; monotone coupling; coupling from the past; uniqueness threshold | ghép cặp theo đường; ghép cặp đơn điệu; ghép cặp từ quá khứ; ngưỡng tính duy nhất |
| 10 | almost uniform sampler; self-reducible counting problem; product estimator | bộ lấy mẫu gần đều; bài toán đếm tự quy dẫn; bộ ước lượng tích |
| 11 | Dirichlet form of a chain; canonical path; congestion of paths | dạng Dirichlet của xích; đường chính tắc; độ tắc nghẽn của các đường |
| 11 | monomer-dimer model; Jerrum-Sinclair chain; near-perfect matching; Broder chain | mô hình monome-đime; xích Jerrum-Sinclair; cặp ghép gần hoàn hảo; xích Broder |
| 12 | edge activity; hole weight; annealing schedule; Jerrum-Sinclair-Vigoda algorithm | hoạt độ của cạnh; trọng số lỗ; lịch ủ; thuật toán Jerrum-Sinclair-Vigoda |

### 5.60 Homotopy type theory (F11)

These words were decided from the plan (docs/plan/97_f11.md) and compared with the registry and with the Vietnamese pages of F4, F6, F7, A2, A3, A10, G1, G4 and G5. They hold for the whole volume. The words of those volumes stay: kiểu đồng nhất (identity type), quy nạp đường (path induction), vận chuyển dọc một đường (transport along a path), tính duy nhất của chứng minh đồng nhất (uniqueness of identity proofs), tiên đề K (axiom K), mô hình grupoit (groupoid model), kiểu co rút được (contractible type), ánh xạ khả nghịch hai phía (bi-invertible map), tiên đề đơn trị (univalence axiom), lý thuyết kiểu đồng luân (homotopy type theory), hàm khử (eliminator), vũ trụ tích lũy (cumulative universe), tính ngoại diên của hàm (function extensionality), tính ngoại diên của mệnh đề (propositional extensionality), kiểu thương (quotient type), tiên đề chọn (axiom of choice), nhóm cơ bản (fundamental group), không gian phủ (covering space), phủ phổ dụng (universal cover), phép treo (suspension), tổng nêm (wedge sum), bó đường tròn (bouquet of circles), hình vuông tích thớ and hình vuông đối tích thớ (pullback and pushout square), bộ đối cân bằng (coequalizer), dãy khớp (exact sequence) and số vòng quấn (winding number).

These words have no firm source and wait for a native reader (#2560): encode-decode method, whiskering, half adjoint equivalence, fibrewise equivalence, fundamental theorem of identity types, transport of structure, mere proposition, mere existence, propositional resizing, higher inductive type, flattening lemma, n-truncation, connected map, fibre sequence, wedge connectivity lemma, stable range, structure identity principle, Rezk completion, stem, stable stem, James-Hopf invariant.

Words that need a choice:

| English | Vietnamese |
|---|---|
| path; loop; path over a path | đường; vòng; đường nằm trên một đường. Đường đi is the word of graph theory, so it is not used here |
| judgmental equality; equality up to a path | đẳng thức phán đoán, said once to be the đẳng thức định nghĩa of F4; bằng nhau sai khác một đường |
| computation rule | quy tắc tính |
| proposition (at most one element) | mệnh đề thuần for the concept, then mệnh đề with a note in each chapter that the universe Prop of Lean is another notion |
| set (a 0-type) | tập hợp; the text says once that it is a type in which each path type is a mệnh đề |
| n-type; level | n-kiểu; bậc |
| truncation | phép chặt cụt. Ngắt is the word of N23 for an asymptotic series |
| n-connected (type, map) | n-liên thông |
| there merely exists | tồn tại thuần túy |
| merely isomorphic | đẳng cấu theo nghĩa tồn tại thuần túy |
| fibre | thớ |
| pullback; pushout (of types) | tích thớ đồng luân; đối tích thớ đồng luân |
| join; wedge; cofibre | phép nối; tổng nêm; đối thớ. Phép nối of dynamical systems in N16 is another thing |
| pole; meridian | cực; kinh tuyến |
| univalent (category) | đơn trị |
| precategory | tiền phạm trù |
| code; to encode; to decode | mã; mã hóa; giải mã |
| retract | cái co rút |
| retraction | phép rút, in F11 only, since phép co rút is the contraction here. F6 and F10 say phép co rút for a retraction |
| wild category | phạm trù hoang dã, as in phân nhánh hoang dã (wild ramification) of G14 |
| strict and univalent universe | vũ trụ ngặt và đơn trị. Chặt is not used for strict |
| object classifier (of higher category theory) | bộ phân loại vật, as bộ phân loại vật con (subobject classifier) of F10. Topos phân loại vật of F10 is another object |
| axiom; scheme | tiên đề; lược đồ quy tắc, since lược đồ is a scheme of G13 |
| "stated"; "open" | "chỉ phát biểu"; "còn mở" with the date |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | judgmental computation rule; based path induction; type-theoretic choice | quy tắc tính theo phán đoán; quy nạp đường có gốc; phép chọn trong lý thuyết kiểu |
| 2 | path concatenation; path over a path; dependent action on paths | phép nối đường; đường nằm trên một đường; tác động phụ thuộc lên đường |
| 2 | homotopy of functions; whiskering; encode-decode method | đồng luân giữa các hàm; phép ghép râu; phương pháp mã hóa và giải mã |
| 2 | pointed type; pointed map; loop space of a type | kiểu có điểm gốc; ánh xạ bảo toàn điểm gốc; không gian vòng của một kiểu |
| 3 | half adjoint equivalence; homotopy fibre of a map of types; contractible map | tương đương nửa liên hợp; thớ đồng luân của một ánh xạ; ánh xạ có thớ co rút được |
| 3 | singleton type; fibrewise equivalence | kiểu một điểm có gốc; tương đương theo từng thớ |
| 3 | fundamental theorem of identity types; homotopy pullback of types | định lý cơ bản về kiểu đồng nhất; tích thớ đồng luân |
| 4 | equivalence induction; weak function extensionality | quy nạp tương đương; tính ngoại diên yếu của hàm |
| 4 | classifying map of a family of types; transport of structure | ánh xạ phân loại của một họ kiểu; vận chuyển cấu trúc |
| 5 | mere proposition; set in type theory; n-type | mệnh đề thuần; tập hợp trong lý thuyết kiểu; n-kiểu |
| 5 | n-truncated map; embedding of types; subtype of a type | ánh xạ n-chặt cụt; phép nhúng giữa các kiểu; kiểu con của một kiểu |
| 5 | Hedberg's theorem; excluded middle for propositions; propositional resizing | định lý Hedberg; luật bài trung cho mệnh đề; phép hạ bậc vũ trụ cho mệnh đề |
| 6 | higher inductive type; point constructor; path constructor | kiểu quy nạp bậc cao; hàm tạo điểm; hàm tạo đường. Hàm tạo is the word of the registry and of F7 for a constructor |
| 6 | circle type; suspension of a type; sphere type | kiểu đường tròn; phép treo của một kiểu; kiểu mặt cầu |
| 6 | homotopy pushout of types; join of types; wedge of pointed types | đối tích thớ đồng luân của các kiểu; phép nối hai kiểu; tổng nêm của các kiểu có điểm gốc |
| 6 | cofibre of a map of types; flattening lemma | đối thớ của một ánh xạ giữa các kiểu; bổ đề làm phẳng |
| 7 | propositional truncation; mere existence; n-truncation | phép chặt cụt mệnh đề; tồn tại thuần túy; phép n-chặt cụt |
| 7 | n-connected type; n-connected map; n-image | kiểu n-liên thông; ánh xạ n-liên thông; n-ảnh |
| 7 | surjective map of types; set quotient of a type | toàn ánh giữa các kiểu; thương tập hợp của một kiểu |
| 8 | homotopy group of a type; universal cover of the circle type | nhóm đồng luân của một kiểu; phủ phổ dụng của kiểu đường tròn |
| 8 | winding number of a loop of the circle type | số vòng quấn của một vòng trong kiểu đường tròn |
| 9 | covering of a type; fibre sequence; long exact sequence of a fibre sequence | phủ của một kiểu; dãy thớ; dãy khớp dài của một dãy thớ |
| 9 | H-space; Hopf construction; Hopf fibration of types | H-không gian; phép dựng Hopf; phân thớ Hopf của các kiểu |
| 10 | wedge connectivity lemma; suspension unit map | bổ đề liên thông của tổng nêm; ánh xạ đơn vị của phép treo |
| 10 | Freudenthal suspension theorem; stable range | định lý treo Freudenthal; miền ổn định |
| 10 | stem; stable stem; James-Hopf invariant | thân, with a few words of explanation at its first use; thân ổn định; bất biến James-Hopf, as bất biến Hopf of G5 |
| 11 | precategory; univalent category; standard notion of structure | tiền phạm trù; phạm trù đơn trị; khái niệm cấu trúc chuẩn |
| 11 | structure identity principle; Rezk completion; magma | nguyên lý đồng nhất cấu trúc; bổ sung đầy đủ Rezk; magma |
| 12 | synthetic homotopy theory | lý thuyết đồng luân tổng hợp |

### 5.61 History of mathematics (F12)

These words were decided from the plan (docs/plan/98_f12.md) and compared with the registry and with the Vietnamese pages of A5, G2, N1, N3, F1, S12, S15, S16, S17, S24, C1, D1 and T1. They hold for the whole volume. The words of those volumes stay: phân số đơn vị (unit fraction), bộ ba Pythagore (Pythagorean triple), số vô tỉ (irrational number), đường cônic (conic section), parabol (parabola), đường elip (ellipse), đường hypebol (hyperbola), tiêu điểm (focus), đường chuẩn (directrix), đường xoắn ốc Archimedes (Archimedean spiral), nguyên lý Cavalieri (principle of Cavalieri), tiên đề song song (parallel postulate), định đề thứ năm của Euclid (Euclid's fifth postulate), tứ giác Saccheri (Saccheri quadrilateral), góc song song (angle of parallelism), đĩa Poincaré (Poincaré disc), thuật toán Euclid (Euclid's algorithm), số dựng được (constructible number), số nguyên tố Fermat (Fermat prime), công thức Cardano (Cardano's formula), giải thức bậc ba (resolvent cubic), giải thức Lagrange (Lagrange resolvent), nhóm Galois (Galois group), giải được bằng căn thức (solvable by radicals), định lý Abel-Ruffini (Abel-Ruffini theorem), số đại số (algebraic number), số siêu việt (transcendental number), tập đếm được (countable set), lập luận đường chéo (diagonal argument), lát cắt Dedekind (Dedekind cut), hội tụ đều (uniform convergence), chuỗi nhị thức (binomial series), phương pháp Newton (Newton's method), chuỗi Leibniz (Leibniz series), tích Euler (Euler product), hàm zeta Riemann (Riemann zeta function) and hàm Weierstrass (Weierstrass function).

These words have no firm source and wait for a native reader (#2560): critical edition, conformal translation, application of areas, symptom of a conic, latus rectum, adequality, fluxion, Madhava's end correction, single false position, inverse-variance weighted mean.

Words that need a choice:

| English | Vietnamese |
|---|---|
| primary source; secondary source | nguồn sơ cấp; nguồn thứ cấp. Nguồn gốc means "origin" in the pages of N1 and D1, so it is not used for a source |
| edition; translation; scan | ấn bản; bản dịch; bản quét |
| opened; not opened (of a source) | đã mở; chưa mở. The text says once what the two words mean in this volume |
| tablet; papyrus; manuscript; folio | tấm đất sét; cuộn giấy cói; bản chép tay; tờ (with recto and verso as mặt trước and mặt sau) |
| scribe | người chép |
| attributed to | được gán cho |
| legend; tradition | truyền thuyết; truyền thống. Huyền thoại is not used, since it says that the story is false |
| BCE; CE | trước Công nguyên; sau Công nguyên, as in the pages of S12, S16 and G2; TCN and CN in figures |
| sexagesimal | cơ số 60. Lục thập phân is said once as the older word; the pages of S12 and S24 use both |
| commensurable; incommensurable | thông ước; vô ước, as in the pages of S12 and F1 |
| postulate (of Euclid); axiom | định đề, as in the pages of G2, S12 and S16; tiên đề. Tiên đề song song (parallel postulate) stays, as in S16 |
| infinite descent | phép lùi vô hạn, as in the pages of F1 |
| method of exhaustion | phương pháp vét cạn. Chứng minh vét cạn of F1 is a proof by cases, and the text says once that the two are different |
| fangcheng rule | quy tắc fangcheng. Phương trình is the Vietnamese reading of the same two Chinese characters, but it means "equation", so it is said once and not used for the rule |
| single false position | phương pháp giả định một lần. Phương pháp dây cung is the regula falsi of C1, another method |
| irreducible case | trường hợp bất khả quy, with casus irreducibilis once, as in A5 |
| height (Cantor) | độ cao của một phương trình đại số, with the name of Cantor each time, since độ cao is a common word |
| "stated"; "open" (of a research claim) | "chỉ phát biểu"; "còn mở" with the date |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | primary source; critical edition; conformal translation | nguồn sơ cấp; ấn bản phê bình; bản dịch sát cấu trúc |
| 1 | conventional radiocarbon age; inverse-variance weighted mean; legend (historical) | tuổi cacbon phóng xạ quy ước; trung bình có trọng số nghịch đảo phương sai; truyền thuyết (lịch sử) |
| 2 | sexagesimal place-value notation; regular number (base sixty); table of reciprocals | cách ghi số theo vị trí cơ số 60; số chính quy (cơ số 60); bảng nghịch đảo |
| 2 | cut-and-paste geometry; Egyptian fraction; 2/n table; single false position | hình học cắt và ghép; phân số Ai Cập; bảng 2/n; phương pháp giả định một lần |
| 3 | incommensurable magnitudes; anthyphairesis; equal ratios (Eudoxus) | các đại lượng vô ước; anthyphairesis (phép trừ qua lại); tỉ số bằng nhau (Eudoxus) |
| 3 | method of exhaustion; application of areas; side and diagonal numbers | phương pháp vét cạn; phép áp diện tích; số cạnh và số đường chéo |
| 4 | mechanical method (Archimedes); symptom of a conic; latus rectum; neusis construction | phương pháp cơ học (Archimedes); tính chất đặc trưng của đường cônic; latus rectum (cạnh thẳng); phép dựng neusis |
| 5 | fangcheng rule; kuttaka; bhavana (composition); Madhava's end correction | quy tắc fangcheng; kuttaka; bhavana (phép hợp); số hạng hiệu chỉnh cuối của Madhava |
| 6 | al-jabr and al-muqabala; Khayyam's construction of a cubic | al-jabr và al-muqabala (phép bù và phép cân bằng); phép dựng phương trình bậc ba của Khayyam |
| 7 | irreducible case (casus irreducibilis) | trường hợp bất khả quy (casus irreducibilis) |
| 8 | Descartes' rule of signs; adequality; method of indivisibles | quy tắc dấu Descartes; adequality (phép gần bằng của Fermat); phương pháp các bất khả phân |
| 8 | fluxion; characteristic triangle | fluxion (lưu số); tam giác đặc trưng |
| 9 | Basel problem; Euler's sine product; problem of the bridges of Königsberg | bài toán Basel; tích sin của Euler; bài toán các cây cầu ở Königsberg |
| 10 | Cauchy's sum theorem; arithmetization of analysis | định lý tổng của Cauchy; số học hóa giải tích |
| 12 | non-Euclidean geometry; height of an algebraic equation (Cantor); Hilbert's problems | hình học phi Euclid; độ cao của một phương trình đại số (Cantor); các bài toán Hilbert |

### 5.62 Lattices and universal algebra (A14)

These words were decided from the plan (docs/plan/99_a14.md) and compared with the registry and with the Vietnamese pages of D13, F2, F6, F8, F10, G1, A3 and A4. They hold for the whole volume. The words of those volumes stay: dàn (lattice), dàn môđula (modular lattice), dàn phân phối (distributive lattice), giao and hội (meet and join), bất khả quy đối với hội (join-irreducible), phần bù trong dàn (complement in a lattice), hệ tập đóng (closure system), bảo toàn thứ tự (order-preserving), dàn con (sublattice), đồng cấu dàn (lattice homomorphism), xích (chain), phản xích (antichain), tập dưới and tập trên (down-set and up-set), đại số Boole (Boolean algebra), nguyên tử (atom), lọc (filter), siêu lọc (ultrafilter), hàm Boole (Boolean function), đồng cấu đại số Boole (homomorphism of Boolean algebras), biểu diễn Stone (Stone representation), ngôn ngữ bậc nhất (first-order language), cấu trúc (structure), cấu trúc con (substructure), hạng thức (term), mô hình hạng thức (term model), siêu tích (ultraproduct), định lý Łoś (Łoś's theorem), liên thông Galois (Galois connection), toán tử bao đóng (closure operator), đại số Heyting (Heyting algebra), nhóm sắp thứ tự được (orderable group), vừa đóng vừa mở (clopen), tập Cantor (Cantor set), hoàn toàn không liên thông (totally disconnected), dàn các nhóm con (subgroup lattice), nhóm thương (quotient group), iđêan (ideal), iđêan nguyên tố (prime ideal), vành thương (quotient ring), tích trực tiếp (direct product), quan hệ tương đương (equivalence relation), tập thương (quotient set) and bổ đề Zorn (Zorn's lemma).

These words have no firm source and wait for a native reader (#2560): polarity, extremally disconnected space, primal algebra, polymorphism, primitive positive formula, minion, height-one identity, near-unanimity term, discriminator term.

Words that need a choice:

| English | Vietnamese |
|---|---|
| algebra (universal algebra) | đại số; the concept is đại số tổng quát, and the front matter says once that đại số is meant theo nghĩa đại số phổ dụng. An algebra over a field is đại số trên một trường |
| variety (of algebras) | đa tạp các đại số, and đa tạp alone after the first use in a chapter. Đa tạp đại số is an algebraic variety of A4 and G13, so it is not used here |
| identity (of algebras) | đồng nhất thức, written s ≈ t. Phần tử đơn vị is the identity element of a group |
| congruence (of an algebra or a lattice) | tương đẳng, in all of A14 (concept algebra-congruence); đồng dư stays only for congruence modulo $n$ of integers, as in A3, A4 and F1 |
| simple algebra | đại số đơn. Đại số đơn trên một trường of A6 is another notion |
| term; term operation; term algebra | hạng thức, as in F2; phép toán hạng thức; đại số hạng thức |
| clone | clone, kept in English, with lớp đóng các phép toán in brackets at the first use in each chapter. Lớp đóng alone is too common a word |
| projection (operation) | phép chiếu, with "phép toán" in front when a projection of linear algebra could be meant |
| polymorphism; Pol | đa cấu; Pol. Đa thức (polynomial) is another thing, and the text says once that Pol never means a polynomial |
| polynomial operation | phép toán đa thức, in Chapter 6 only |
| primitive positive (pp) formula | công thức dương nguyên thủy (công thức pp). Công thức nguyên thủy of F8 is the primitive formula, another notion |
| order-preserving map; monotone Boolean function | ánh xạ bảo toàn thứ tự; hàm Boole đơn điệu. Đơn điệu is used only for Boolean functions and for maps of chains |
| ordered group; orderable group | nhóm sắp thứ tự (a group with a fixed order); nhóm sắp thứ tự được (F8: a group that has one) |
| lattice-ordered group | nhóm sắp thứ tự dàn, with l-nhóm as the short form |
| compact element (of a lattice); compact space | phần tử compact; không gian compact, as in G1 |
| completion (Dedekind-MacNeille) | bổ sung đầy đủ Dedekind-MacNeille, as the word bổ sung đầy đủ of N1 and N3 |
| prime filter; prime ideal (of a lattice) | lọc nguyên tố; iđêan nguyên tố của dàn |
| Mal'cev; Jónsson; Hölder; Janov-Mučnik | the names as in the sources: Mal'cev, Jónsson, Hölder, Janov-Mučnik, without Vietnamese spelling |
| "stated"; "open" (of a research problem) | "chỉ phát biểu"; "còn mở" with the date, as in D13 |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | complete lattice; order-preserving map; ideal of a lattice; filter of a lattice | dàn đầy đủ; ánh xạ bảo toàn thứ tự; iđêan của dàn; lọc của dàn |
| 1 | Knaster-Tarski theorem; closure operator; compact element; algebraic closure operator | định lý Knaster-Tarski; toán tử bao đóng; phần tử compact; toán tử bao đóng đại số |
| 1 | algebraic lattice; polarity; Dedekind-MacNeille completion | dàn đại số; phép đối cực; bổ sung đầy đủ Dedekind-MacNeille |
| 2 | prime filter; prime ideal of a lattice; prime ideal theorem for distributive lattices | lọc nguyên tố; iđêan nguyên tố của dàn; định lý iđêan nguyên tố cho dàn phân phối |
| 2 | representation of distributive lattices; monotone Boolean function; free distributive lattice | biểu diễn dàn phân phối; hàm Boole đơn điệu; dàn phân phối tự do |
| 3 | zero-dimensional space; Stone space; algebra of clopen sets | không gian không chiều; không gian Stone; đại số các tập vừa đóng vừa mở |
| 3 | Stone duality; free Boolean algebra; extremally disconnected space | đối ngẫu Stone; đại số Boole tự do; không gian cực kỳ không liên thông |
| 4 | Priestley space; Priestley duality; spectral space | không gian Priestley; đối ngẫu Priestley; không gian phổ |
| 5 | partially ordered group; positive cone; ordered group; lattice-ordered group | nhóm sắp thứ tự bộ phận; nón dương; nhóm sắp thứ tự; nhóm sắp thứ tự dàn |
| 5 | Archimedean ordered group; Hölder's theorem; convex subgroup | nhóm sắp thứ tự Archimedes; định lý Hölder; nhóm con lồi |
| 6 | algebra (universal algebra); homomorphism of algebras; direct product of algebras | đại số tổng quát, and đại số in the text; đồng cấu đại số; tích trực tiếp của các đại số |
| 6 | congruence of an algebra; quotient algebra; congruence lattice; principal congruence | tương đẳng của đại số; đại số thương; dàn tương đẳng; tương đẳng chính |
| 6 | Grätzer-Schmidt theorem; finite lattice representation problem; factor congruence | định lý Grätzer-Schmidt; bài toán biểu diễn dàn hữu hạn; tương đẳng nhân tử |
| 6 | subdirect product; subdirectly irreducible algebra; simple algebra (universal algebra); Birkhoff's subdirect representation theorem | tích trực tiếp con của các đại số; đại số bất khả quy trực tiếp con; đại số đơn; định lý biểu diễn trực tiếp con của Birkhoff |
| 6 | directly indecomposable algebra; unary polynomial; monolith | đại số không phân tích trực tiếp được; đa thức một ngôi; monolith |
| 7 | variety (of algebras); term algebra; term operation; identity (of algebras); equational theory | đa tạp các đại số; đại số hạng thức; phép toán hạng thức; đồng nhất thức; lý thuyết đẳng thức |
| 7 | free algebra of a class; Birkhoff's HSP theorem; fully invariant congruence | đại số tự do của một lớp; định lý HSP của Birkhoff; tương đẳng bất biến hoàn toàn |
| 7 | completeness of equational logic; locally finite variety | tính đầy đủ của logic đẳng thức (định lý đầy đủ của Birkhoff); đa tạp hữu hạn địa phương |
| 8 | congruence permutable variety; Mal'cev term; Mal'cev's theorem; n-permutable variety | đa tạp có tương đẳng giao hoán; hạng thức Mal'cev; định lý Mal'cev; đa tạp n-giao hoán |
| 8 | Mal'cev condition; congruence modular variety; Day terms | điều kiện Mal'cev; đa tạp có tương đẳng môđula; các hạng thức Day |
| 9 | congruence distributive variety; Jónsson terms; majority term; Jónsson's lemma | đa tạp có tương đẳng phân phối; các hạng thức Jónsson; hạng thức đa số; bổ đề Jónsson |
| 9 | arithmetical variety; Pixley term; near-unanimity term; Baker-Pixley theorem | đa tạp số học; hạng thức Pixley; hạng thức gần nhất trí; định lý Baker-Pixley |
| 9 | primal algebra; discriminator term | đại số nguyên thủy; hạng thức phân biệt |
| 10 | clone; projection (operation); lattice of clones; clone of term operations | clone (lớp đóng các phép toán); phép chiếu; dàn các clone; clone các phép toán hạng thức |
| 10 | polymorphism; invariant relation; relational clone; clone homomorphism | đa cấu; quan hệ bất biến; clone quan hệ; đồng cấu clone |
| 10 | idempotent algebra; Taylor term; height-one identity; minion homomorphism | đại số lũy đẳng; hạng thức Taylor; đồng nhất thức độ cao một; đồng cấu minion |
| 10 | Taylor's theorem (universal algebra); minimal clone; maximal clone; Rosenberg's theorem | định lý Taylor (đại số phổ dụng); clone tối tiểu; clone tối đại; định lý Rosenberg |
| 11 | primitive positive formula; pp-definable relation; Geiger's theorem | công thức dương nguyên thủy; quan hệ định nghĩa được bởi công thức pp; định lý Geiger |
| 11 | Galois connection Pol-Inv; local closure | liên thông Galois Pol-Inv; bao đóng địa phương |
| 12 | self-dual Boolean function; affine Boolean function; Post's completeness theorem | hàm Boole tự đối ngẫu; hàm Boole afin; định lý đầy đủ của Post |
| 12 | Post's lattice; Janov-Mučnik theorem | dàn Post; định lý Janov-Mučnik |

### 5.63 Noncommutative rings (A18)

These words were decided from the plan (docs/plan/100_a18.md) and compared with the registry and with the Vietnamese pages of A3, A4, A6, A9 and A10. They hold for the whole volume. The words of those volumes stay: vành chia (division ring), vành đơn (simple ring), vành nửa đơn (semisimple ring), căn Jacobson (Jacobson radical), iđêan nil (nil ideal), iđêan lũy linh (nilpotent ideal), linh hóa tử (annihilator), vành đối (opposite ring), đại số nhóm (group algebra), đại số đơn tâm (central simple algebra), tập nhân (multiplicative set) and trường các thương (field of fractions).

These words have no firm source and wait for a native reader (#2560): left reversible, uniform dimension, singular ideal, m-system, symbol of an operator, noncrossed product, uniformly recurrent word, directly finite ring, unique product group, holonomic module, potent ring (vành potent, a word of Section 5.6 only), bilateral shift (phép dịch chuyển hai phía).

Words that need a choice:

| English | Vietnamese |
|---|---|
| left ideal; right ideal; ideal | iđêan trái; iđêan phải; iđêan (two-sided, hai phía is added only where a reader could doubt) |
| left Noetherian; left Artinian; left Ore; left Goldie | Noether trái; Artin trái; Ore trái; Goldie trái. The side comes after the name |
| ring of left fractions | vành các thương trái. Vành thương is the quotient ring R/I and is never used for fractions |
| division ring of fractions | vành chia các thương |
| left denominator set | tập mẫu số trái |
| regular element | phần tử chính quy (not a zero divisor on either side) |
| left reversible; reversibility (of a multiplicative set) | thuận nghịch trái; tính thuận nghịch. Khả đảo and khả nghịch are only for invertible |
| prime ring; semiprime ring | vành nguyên tố; vành nửa nguyên tố |
| primitive ring; semiprimitive ring | vành nguyên thủy; vành nửa nguyên thủy. Phần tử nguyên thủy of a field extension is another notion |
| prime radical; upper nilradical | căn nguyên tố; căn nil trên |
| essential submodule | môđun con cốt yếu, as mở rộng cốt yếu of A10 |
| uniform module; uniform dimension | môđun đều; chiều đều. Hội tụ đều has the same word and no confusion is possible |
| density (Jacobson) | tính trù mật; định lý trù mật Jacobson |
| crossed product; factor set | tích chéo; hệ nhân tử, as in A10 |
| skew polynomial ring; skew derivation | vành đa thức xoắn; đạo hàm xoắn. "Twisted" is xoắn too, and the notation tells the two apart |
| normal form; normal element | dạng chuẩn; phần tử chuẩn tắc |
| quantum plane; quantum torus | mặt phẳng lượng tử; hình xuyến lượng tử |
| polynomial identity; algebra with an identity | đồng nhất thức đa thức; đại số thỏa một đồng nhất thức đa thức, PI-đại số in short. An algebra with a unit element is đại số có đơn vị |
| central polynomial | đa thức tâm |
| growth (of an algebra) | sự tăng trưởng; hàm tăng trưởng, as in the words of N1 on functions |
| filtration; graded | lọc; phân bậc, as in A9 |
| holonomic | holonom |
| unit (of a ring); trivial unit | phần tử khả nghịch; phần tử khả nghịch tầm thường. Đơn vị alone is the element 1 |
| trace on a group ring; matrix trace | vết trên đại số nhóm (tr); vết của ma trận (Tr) |
| "stated"; "open"; "a preprint claims" | "chỉ phát biểu"; "còn mở" with the date; "một bản thảo ... khẳng định", with "chưa qua phản biện" and the date |
| Ore, Goldie, Levitzki, Köthe, Shirshov, Malcev, Gelfand-Kirillov | the names as in the English text, without Vietnamese spelling |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | Weyl algebra in n variables; filtered ring; symbol of a differential operator; Bernstein filtration | đại số Weyl n biến; vành lọc; ký hiệu của toán tử vi phân; lọc Bernstein |
| 1 | ring of differential operators; Dixmier conjecture; Jacobian conjecture; Stafford's theorem | vành các toán tử vi phân; giả thuyết Dixmier; giả thuyết Jacobi; định lý Stafford |
| 2 | Ore condition; left denominator set; ring of left fractions; Ore domain; division ring of fractions | điều kiện Ore; tập mẫu số trái; vành các thương trái; miền Ore; vành chia các thương |
| 3 | prime ideal of a noncommutative ring; prime ring; semiprime ring | iđêan nguyên tố của vành không giao hoán; vành nguyên tố; vành nửa nguyên tố |
| 3 | m-system; prime radical; Levitzki's theorem | m-hệ; căn nguyên tố; định lý Levitzki |
| 4 | essential submodule; uniform module; uniform dimension; left annihilator of a set | môđun con cốt yếu; môđun đều; chiều đều; linh hóa tử trái của một tập |
| 4 | singular ideal; Goldie ring; Goldie's theorem; Goldie rank | iđêan suy biến; vành Goldie; định lý Goldie; hạng Goldie |
| 5 | primitive ring; primitive ideal; semiprimitive ring | vành nguyên thủy; iđêan nguyên thủy; vành nửa nguyên thủy |
| 5 | Jacobson density theorem; Jacobson's commutativity theorem | định lý trù mật Jacobson; định lý giao hoán Jacobson |
| 6 | cyclic algebra; twisted Laurent series; noncrossed product; relative Brauer group | đại số cyclic; chuỗi Laurent xoắn; đại số không phải tích chéo; nhóm Brauer tương đối |
| 7 | skew polynomial ring; skew derivation; quantum plane; quantum torus; quantum Weyl algebra | vành đa thức xoắn; đạo hàm xoắn; mặt phẳng lượng tử; hình xuyến lượng tử; đại số Weyl lượng tử |
| 8 | polynomial identity of a ring; PI-algebra; standard identity; Amitsur-Levitzki theorem | đồng nhất thức đa thức của vành; PI-đại số; đồng nhất thức chuẩn; định lý Amitsur-Levitzki |
| 8 | Kaplansky's theorem on PI-algebras; Shirshov's theorem; uniformly recurrent word; Kurosh problem | định lý Kaplansky về PI-đại số; định lý Shirshov; từ hồi quy đều; bài toán Kurosh |
| 9 | central polynomial; Formanek polynomial; Rowen's theorem | đa thức tâm; đa thức Formanek; định lý Rowen |
| 9 | Posner's theorem; PI-degree; ring of generic matrices | định lý Posner; PI-bậc; vành các ma trận tổng quát |
| 10 | growth of an algebra; Gelfand-Kirillov dimension; monomial algebra; Bergman gap theorem | sự tăng trưởng của đại số; chiều Gelfand-Kirillov; đại số đơn thức; định lý khoảng trống Bergman |
| 11 | good filtration; multiplicity of a module over the Weyl algebra; holonomic module | lọc tốt; bội của môđun trên đại số Weyl; môđun holonom |
| 11 | Bernstein's inequality for modules over the Weyl algebra; Bernstein-Sato polynomial | bất đẳng thức Bernstein cho môđun trên đại số Weyl; đa thức Bernstein-Sato |
| 12 | upper nilradical; Köthe problem; unique product group | căn nil trên; bài toán Köthe; nhóm có tích duy nhất |
| 12 | zero divisor conjecture; unit conjecture; trivial unit; direct finiteness conjecture | giả thuyết ước của không; giả thuyết phần tử khả nghịch; phần tử khả nghịch tầm thường; giả thuyết hữu hạn trực tiếp |
| 12 | directly finite ring; trace on a group ring; Promislow group | vành hữu hạn trực tiếp; vết trên vành nhóm; nhóm Promislow |

### 5.64 Kac-Moody algebras (A20)

These words were decided from the plan (docs/plan/101_a20.md) and compared with the registry and with the Vietnamese pages of A2, A3, A6, A9 and A15. They hold for the whole volume. The words of those volumes stay: ma trận Cartan (Cartan matrix), sơ đồ Dynkin (Dynkin diagram), hệ nghiệm (root system), nghiệm đơn (simple root), không gian nghiệm (root space), dây nghiệm (root string), dàn nghiệm and dàn trọng (root lattice and weight lattice), nhóm Weyl (Weyl group), buồng Weyl (Weyl chamber), trọng trội (dominant weight), trọng cơ bản (fundamental weight), vectơ trọng cao nhất (highest weight vector), môđun Verma (Verma module), hệ thức Serre (Serre relations), phần tử Casimir (Casimir element), đại số bao phổ dụng (universal enveloping algebra), đại số con Cartan (Cartan subalgebra), phép suy dẫn (derivation), mở rộng tâm (central extension), hàm theta (theta function), tích ba Jacobi (Jacobi triple product) and dạng modula (modular form).

These words have no firm source and wait for a native reader (#2560): mark and comark, alcove, Tits cone, realization of a matrix, null root, string function, central charge, conformal weight, coset construction, vertex operator, vertex algebra, mutual locality, moonshine.

Words that need a choice:

| English | Vietnamese |
|---|---|
| affine | afin, also in đại số Lie afin, nhóm Weyl afin and sơ đồ Dynkin afin |
| matrix of finite, affine, indefinite type | ma trận kiểu hữu hạn; kiểu afin; kiểu bất định. An indefinite quadratic form stays dạng không xác định |
| real root; imaginary root | nghiệm thực; nghiệm ảo. A real solution of an equation is nghiệm thực too, so a page that uses both writes nghiệm thực của phương trình for the solution |
| null root ($\delta$) | nghiệm ảo cơ sở $\delta$. Nghiệm không is not used, because it reads as the solution 0 |
| multiplicity (of a root) | bội |
| marks; comarks | các nhãn; các đối nhãn |
| symmetrizable | đối xứng hóa được, as chéo hóa được |
| realization (of a matrix) | thể hiện. Biểu diễn is a representation and is never used here |
| loop algebra; twisted loop algebra | đại số vòng; đại số vòng xoắn. Khuyên is a loop of a graph |
| level (of a weight, of a module) | mức. "At level $k$" is ở mức $k$ |
| critical level | mức tới hạn |
| cocycle (of a Lie algebra) | 2-đối chu trình |
| integrable (module) | khả tích |
| locally nilpotent | lũy linh địa phương |
| restricted module | môđun hạn chế |
| evaluation module | môđun lấy giá trị, as ánh xạ lấy giá trị of G1. Định giá is a valuation |
| unitary | unita |
| contravariant form | dạng phản biến |
| character (of a module) | đặc trưng |
| denominator (of the character formula); denominator identity | mẫu thức; đồng nhất thức mẫu thức |
| specialization; principal specialization | sự chuyên biệt hóa; sự chuyên biệt hóa chính |
| normal ordering | sắp thứ tự chuẩn. Dạng chuẩn is a normal form |
| oscillator; vacuum | dao động tử; chân không |
| central charge | điện tích trung tâm |
| conformal weight | trọng bảo giác |
| weight (of a modular form) | trọng số, as in 5.12 on Riemann surfaces. Trọng alone is a weight of a module |
| modular group; modular transformation | nhóm modula; phép biến đổi modula |
| string (of weights); string function | dây; hàm dây |
| formal distribution | phân bố hình thức |
| field (in a vertex algebra) | trường toán tử. Trường alone is a field of scalars |
| locality; mutually local | tính địa phương; địa phương với nhau |
| moonshine | moonshine, not translated and in upright letters |
| "stated"; "open"; "a preprint claims" | "chỉ phát biểu"; "còn mở" with the date; "một bản thảo ... khẳng định", with "chưa qua phản biện" and the date |
| Kac, Moody, Macdonald, Virasoro, Sugawara, Verlinde, Borcherds, McKay, Thompson | the names as in the English text, without Vietnamese spelling |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | generalized Cartan matrix; symmetrizable matrix; affine Cartan matrix; indefinite type; hyperbolic matrix | ma trận Cartan suy rộng; ma trận đối xứng hóa được; ma trận Cartan afin; kiểu bất định; ma trận hyperbolic |
| 1 | affine Dynkin diagram; marks and comarks; dual Coxeter number | sơ đồ Dynkin afin; các nhãn và các đối nhãn; số Coxeter đối ngẫu |
| 2 | realization of a matrix; Kac-Moody algebra; Chevalley generators; Chevalley involution | thể hiện của ma trận; đại số Kac-Moody; các phần tử sinh Chevalley; phép đối hợp Chevalley |
| 2 | triangular decomposition; multiplicity of a root; locally nilpotent operator | phân tích tam giác; bội của một nghiệm; toán tử lũy linh địa phương |
| 3 | standard invariant form; Weyl vector of a Kac-Moody algebra; restricted module; Casimir operator of a Kac-Moody algebra | dạng bất biến chuẩn; vectơ Weyl của đại số Kac-Moody; môđun hạn chế; toán tử Casimir của đại số Kac-Moody |
| 3 | null root; canonical central element; normalized invariant form | nghiệm ảo cơ sở; phần tử tâm chính tắc; dạng bất biến chuẩn hóa |
| 4 | Weyl group of a Kac-Moody algebra; real root; imaginary root; Tits cone | nhóm Weyl của đại số Kac-Moody; nghiệm thực; nghiệm ảo; nón Tits |
| 4 | affine Weyl group; alcove; affine root system | nhóm Weyl afin; hốc; hệ nghiệm afin |
| 5 | central extension of a Lie algebra; 2-cocycle of a Lie algebra; loop algebra; affine Lie algebra | mở rộng tâm của đại số Lie; 2-đối chu trình của đại số Lie; đại số vòng; đại số Lie afin |
| 5 | level of a weight; twisted loop algebra; homogeneous Heisenberg subalgebra; evaluation module | mức của một trọng; đại số vòng xoắn; đại số con Heisenberg thuần nhất; môđun lấy giá trị |
| 6 | category O; integrable module; dominant weight of a Kac-Moody algebra; maximal weight | phạm trù O; môđun khả tích; trọng trội của đại số Kac-Moody; trọng cực đại |
| 6 | contravariant Hermitian form; unitary highest weight module | dạng Hermite phản biến; môđun trọng cao nhất unita |
| 7 | Weyl-Kac character formula; denominator identity; Gabber-Kac theorem; principal specialization | công thức đặc trưng Weyl-Kac; đồng nhất thức mẫu thức; định lý Gabber-Kac; sự chuyên biệt hóa chính |
| 8 | Macdonald identities; strange formula; quintuple product identity | các đồng nhất thức Macdonald; công thức lạ; đồng nhất thức tích năm |
| 9 | Witt algebra; Virasoro algebra; central charge; oscillator representation; normal ordering | đại số Witt; đại số Virasoro; điện tích trung tâm; biểu diễn dao động tử; sắp thứ tự chuẩn |
| 9 | Sugawara construction; conformal weight; modular anomaly; coset construction; critical level; Kac determinant | cách dựng Sugawara; trọng bảo giác; dị thường modula; cách dựng lớp kề; mức tới hạn; định thức Kac |
| 10 | theta function of degree k; Kac-Peterson formula; modular S-matrix; string function; Verlinde formula | hàm theta bậc k; công thức Kac-Peterson; ma trận S modula; hàm dây; công thức Verlinde |
| 11 | formal distribution; mutual locality; Fock space of a lattice; vertex operator; basic representation | phân bố hình thức; tính địa phương với nhau; không gian Fock của một dàn; toán tử đỉnh; biểu diễn cơ bản |
| 11 | Frenkel-Kac construction; boson-fermion correspondence; vertex algebra | cách dựng Frenkel-Kac; tương ứng boson-fermion; đại số đỉnh |
| 12 | Borcherds algebra; imaginary simple root; moonshine module; McKay-Thompson series | đại số Borcherds; nghiệm đơn ảo; môđun moonshine; chuỗi McKay-Thompson |
| 12 | monstrous moonshine; monster Lie algebra; umbral moonshine | moonshine quái vật; đại số Lie quái vật; moonshine umbral |

A20 Chapter 7 (the Weyl-Kac character formula) chose these words. The registry gives công thức đặc trưng Weyl-Kac, đồng nhất thức mẫu thức, định lý Gabber-Kac, sự chuyên biệt hóa chính, hệ thức Serre, đại số Lie tự do and đặc trưng hình thức. The standard invariant form of Chapter 3 is always dạng bất biến chuẩn, as in the row of Chapter 3 above, because dạng chuẩn is a normal form. In a history, "Kac stated the formula" is "Kac phát biểu công thức", because "chỉ phát biểu" marks a theorem that this book does not prove.

| English | Vietnamese |
|---|---|
| formal sum; support; locally finite (family) | tổng hình thức; giá; hữu hạn địa phương |
| radical (the ideal $\mathfrak{r}$ of Chapter 2); Serre elements | căn; các phần tử Serre |
| Bernstein-Gelfand-Gelfand resolution; homology of $\mathfrak{n}_-$ with coefficients in $L$ | giải thức Bernstein-Gelfand-Gelfand; đồng điều của $\mathfrak{n}_-$ với hệ số trong $L$ |
| chains; boundary (operator) | các xích; toán tử bờ |
| depth (of a weight); transpose (of a matrix); constant term | độ sâu; ma trận chuyển vị; số hạng hằng |
| basic module; partitions of $k$ into odd parts | môđun cơ bản; các phân hoạch của $k$ thành các phần lẻ |
| maximal choice (of Mathieu) | lựa chọn cực đại |
| Schubert variety; Demazure character formula; vanishing theorem | đa tạp Schubert; công thức đặc trưng Demazure; định lý triệt tiêu |
| truncated identity; well-ordered support | đồng nhất thức cắt cụt; giá được sắp thứ tự tốt |

A20 Chapter 8 (the Macdonald identities and Jacobi's triple product) chose these words. The registry gives các đồng nhất thức Macdonald, công thức lạ and đồng nhất thức tích năm, and the volume gives tích ba Jacobi. The lattice $M$ is "dàn sinh bởi $\dot W\theta$", in the form of Chapter 4. The weights $d(5\beta)$ of the theta series in Section 8 are trọng số, as the weight of a modular form in the rows above, because trọng alone is a weight of a module.

| English | Vietnamese |
|---|---|
| Euler's product; Euler's pentagonal number theorem; pentagonal number; triangular number | tích Euler; định lý số ngũ giác Euler; số ngũ giác; số tam giác |
| partition into distinct parts; partition numbers $p(n)$; Franklin's involution | phân hoạch thành các phần phân biệt; các số phân hoạch $p(n)$; phép đối hợp Franklin |
| product side; sum side; alternating sum | vế tích; vế tổng; tổng đan dấu |
| substitution (in a formal power series); group ring | phép thế; vành nhóm |
| real span; squared length | bao tuyến tính thực; bình phương độ dài |
| signed dimension; adjoint module; harmonic polynomial; Laplace operator | số chiều có dấu; môđun phụ hợp; đa thức điều hòa; toán tử Laplace |
| Dedekind eta function; Jacobi theta function; shifted lattice; zeros (of a function, as of $\vartheta$); coefficients that are $0$ | hàm eta Dedekind; hàm theta Jacobi; dàn bị dời; không điểm (only for a function); hệ số bằng $0$ |
| Rogers-Ramanujan identities; Ramanujan congruences; difference-two condition; standard modules | các đẳng thức Rogers-Ramanujan; đồng dư thức Ramanujan; điều kiện hiệu hai; các môđun chuẩn (standard modules), with the English at the first use |
| twisted matrices; Kac's numbering | các ma trận xoắn; cách đánh số của Kac |
| primitive cube root of unity | căn bậc ba nguyên thủy của đơn vị |

### 5.65 Dimension and continua (G27)

These words were decided from the plan (docs/plan/102_g27.md) and compared with the registry and with the Vietnamese pages of G5, G1 and N3. They hold for the whole volume. The words of those volumes stay: phủ mở (open cover), số Lebesgue (Lebesgue number), tập Cantor (Cantor set), khối lập phương Hilbert (Hilbert cube), khối lập phương Cantor (Cantor cube), ε-xích (ε-chain), điểm cắt (cut point), đường cong sin của nhà tôpô (topologist's sine curve), hoàn toàn không liên thông (totally disconnected), không gian Baire (Baire space), tập gầy (meagre set), không gian Ba Lan (Polish space), nhóm tôpô (topological group), đa tạp tôpô (topological manifold), không gian paracompact (paracompact space), họ hữu hạn địa phương (locally finite family), σ-hữu hạn địa phương (σ-locally finite), phân hoạch đơn vị (partition of unity), compact hóa một điểm (one-point compactification), compact hóa Stone-Čech (Stone-Čech compactification), phức đơn hình (simplicial complex), phép chia trọng tâm (barycentric subdivision), sao mở (open star), phép co rút lên một không gian con (retraction), phép co rút biến dạng (deformation retraction), không gian co rút được (contractible space), tính chất điểm bất động (fixed point property), định lý bất biến miền (invariance of domain), giới hạn thuận (direct limit), trụ ánh xạ (mapping cylinder), nón trên một không gian (cone on a space) and tính chất mở rộng đồng luân (homotopy extension property). The back matter of G5 already writes bông tai Hawaii (Hawaiian earring) and giả cung (pseudo-arc), and G27 keeps both.

These words have no firm source and wait for a native reader (#2560): composant, crooked chain, span of a continuum, absolute extensor, Z-set, strongly universal, near homeomorphism, cell-like, fine homotopy equivalence, pseudo-interior, buckethandle, boundary bumping.

Words that need a choice:

| English | Vietnamese |
|---|---|
| dimension (of a space): covering dimension; small and large inductive dimension | chiều, as "X có chiều n"; chiều phủ; chiều quy nạp nhỏ và chiều quy nạp lớn. G5 writes số chiều for the invariance of dimension and A1 for vector spaces; G27 writes số chiều only when it recalls those results |
| cohomological dimension; extension dimension | chiều đối đồng điều; chiều mở rộng |
| zero-dimensional; n-dimensional; finite-dimensional, infinite-dimensional (of a space) | 0 chiều, as "không gian 0 chiều"; n chiều; hữu hạn chiều, vô hạn chiều. A page about spaces never links these words to the vector-space ids of A1 |
| order (of a cover) | cấp của một phủ. Bậc stays the degree of a map |
| refinement; star refinement; barycentric refinement | phủ mịn hơn, as in G1; phủ mịn hơn hình sao; phủ mịn hơn trọng tâm |
| shrinking (of a cover) | phủ co của một phủ |
| discrete family; point-finite family | họ rời rạc; họ hữu hạn điểm |
| nerve (of a cover); canonical map into the nerve | thần kinh của một phủ; ánh xạ chính tắc vào thần kinh |
| partition between two sets | vách ngăn giữa hai tập. Phân hoạch stays a partition of a set |
| ε-map | ε-ánh xạ |
| compactification; remainder | compact hóa; phần dư |
| zero set; z-filter; z-ultrafilter | tập không điểm; z-bộ lọc; z-siêu lọc |
| C*-embedded | nhúng C*, as "A nhúng C* trong X" |
| general position | vị trí tổng quát |
| universal space | không gian phổ dụng |
| Čech cohomology of a compact pair | đối đồng điều Čech của cặp compact. G14 has the word for sheaves; this volume never drops "của cặp compact" in a definition |
| inverse limit of spaces | giới hạn ngược của các không gian. Giới hạn ngược alone is A5's, for groups and modules |
| absolute retract; absolute neighbourhood retract | co rút tuyệt đối; co rút lân cận tuyệt đối. A retract of X is một co rút của X, as in G5; "co rút được" stays contractible |
| locally contractible | co rút được địa phương |
| absolute extensor | không gian mở rộng tuyệt đối |
| continuum, continua | continuum, số nhiều các continuum, not translated. Continuum of the continuum hypothesis stays lực lượng continuum |
| arc (in topology); arcwise connected | cung; liên thông cung. A page that also has an arc of a circle writes cung tôpô once |
| Peano continuum | continuum Peano |
| decomposable; indecomposable; hereditarily indecomposable | phân tích được; không phân tích được; không phân tích được di truyền |
| composant | composant, not translated |
| chain (of open sets); chainable | xích, as ε-xích of N3; xích được |
| crooked (chain) | xích gấp khúc |
| pseudo-arc; pseudo-circle; circle of pseudo-arcs | giả cung; giả đường tròn; đường tròn các giả cung |
| solenoid; buckethandle | solenoid; quai xô (continuum Knaster) |
| span (of a continuum) | span của một continuum. Bao tuyến tính stays the span of vectors |
| topologically homogeneous | thuần nhất tôpô. Không gian thuần nhất alone is G2's |
| micro-transitive | vi bắc cầu |
| Borel set; analytic set; Baire property | tập Borel; tập giải tích; tính chất Baire. Here they are defined in plain words, without links |
| Z-set; strongly universal | Z-tập; phổ dụng mạnh |
| cell-like set; cell-like map | tập dạng ô; ánh xạ dạng ô |
| near homeomorphism; shrinking criterion | gần đồng phôi; tiêu chuẩn co của Bing |
| fine homotopy equivalence | tương đương đồng luân mịn |
| pseudo-interior | giả phần trong |
| disjoint-cells property | tính chất ô rời nhau |
| "stated"; "open"; "a preprint claims" | "chỉ phát biểu"; "còn mở" with the date; "một bản thảo ... khẳng định", with "chưa qua phản biện" and the date |
| Peano, Hilbert, Hahn, Mazurkiewicz, Sperner, Menger, Nöbeling, Čech, Pontryagin, Dranishnikov, Borsuk, Dugundji, Bing, Effros, Toruńczyk | the names as in the English text, without Vietnamese spelling |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | space-filling curve; Hilbert curve; Peano continuum; Hahn-Mazurkiewicz theorem | đường cong lấp đầy; đường cong Hilbert; continuum Peano; định lý Hahn-Mazurkiewicz |
| 1 | arc; arcwise connected; Sperner's lemma; KKM lemma | cung; liên thông cung; bổ đề Sperner; bổ đề KKM |
| 2 | star refinement; barycentric refinement; discrete family; σ-discrete family | phủ mịn hơn hình sao; phủ mịn hơn trọng tâm; họ rời rạc; họ σ-rời rạc |
| 2 | point-finite family; shrinking; nerve of a cover; canonical map into the nerve | họ hữu hạn điểm; phủ co; thần kinh của một phủ; ánh xạ chính tắc vào thần kinh |
| 3 | compactification; zero set; z-filter; z-ultrafilter | compact hóa; tập không điểm; z-bộ lọc; z-siêu lọc |
| 3 | C*-embedded; Wallman compactification; remainder of the Stone-Čech compactification | nhúng C*; compact hóa Wallman; phần dư của compact hóa Stone-Čech |
| 4 | order of a cover; covering dimension; ε-map | cấp của một phủ; chiều phủ; ε-ánh xạ |
| 5 | small inductive dimension; large inductive dimension; partition between two sets; Erdős space | chiều quy nạp nhỏ; chiều quy nạp lớn; vách ngăn giữa hai tập; không gian Erdős |
| 6 | Lebesgue's covering theorem; Cantor-manifold; countable-dimensional space; strongly infinite-dimensional space | định lý phủ Lebesgue; đa tạp Cantor; không gian chiều đếm được; không gian vô hạn chiều mạnh |
| 7 | map in general position; Nöbeling space; Menger compactum; Menger curve | ánh xạ ở vị trí tổng quát; không gian Nöbeling; compactum Menger; đường cong Menger |
| 7 | universal space; Menger-Nöbeling theorem; van Kampen-Flores theorem | không gian phổ dụng; định lý Menger-Nöbeling; định lý van Kampen-Flores |
| 8 | Čech cohomology of a compact pair; inverse limit of spaces; cohomological dimension | đối đồng điều Čech của cặp compact; giới hạn ngược của các không gian; chiều đối đồng điều |
| 8 | Hopf's extension theorem; Pontryagin surface; extension dimension | định lý mở rộng Hopf; mặt Pontryagin; chiều mở rộng |
| 9 | absolute retract; absolute neighbourhood retract; absolute extensor; Dugundji's extension theorem | co rút tuyệt đối; co rút lân cận tuyệt đối; không gian mở rộng tuyệt đối; định lý mở rộng Dugundji |
| 9 | Kuratowski-Wojdysławski embedding; Borsuk's homotopy extension theorem; locally contractible space; Hawaiian earring | phép nhúng Kuratowski-Wojdysławski; định lý mở rộng đồng luân Borsuk; không gian co rút được địa phương; bông tai Hawaii |
| 10 | continuum; boundary bumping theorem; chainable continuum; indecomposable continuum; buckethandle | continuum; định lý chạm biên; continuum xích được; continuum không phân tích được; quai xô |
| 10 | solenoid; composant; crooked chain; hereditarily indecomposable continuum; pseudo-arc | solenoid; composant; xích gấp khúc; continuum không phân tích được di truyền; giả cung |
| 11 | topologically homogeneous space; Effros's theorem; micro-transitive action; span of a continuum | không gian thuần nhất tôpô; định lý Effros; tác động vi bắc cầu; span của một continuum |
| 11 | weakly chainable continuum; circle of pseudo-arcs; pseudo-circle | continuum xích được yếu; đường tròn các giả cung; giả đường tròn |
| 12 | pseudo-interior; Z-set; strongly universal space; near homeomorphism; Bing's shrinking criterion | giả phần trong; Z-tập; không gian phổ dụng mạnh; gần đồng phôi; tiêu chuẩn co của Bing |
| 12 | cell-like set; cell-like map; fine homotopy equivalence; disjoint-cells property; Hilbert cube manifold | tập dạng ô; ánh xạ dạng ô; tương đương đồng luân mịn; tính chất ô rời nhau; đa tạp khối lập phương Hilbert |

### 5.66 Monte Carlo methods (C13)

These words were decided from the plan (docs/plan/103_c13.md) and compared with the registry and with the Vietnamese pages of P1, P3, P4, C1, D4 and D15. They hold for the whole volume. The words of those volumes stay: xích Markov (Markov chain), hạch Markov (Markov kernel), phân phối dừng (stationary distribution), độ đo bất biến của xích (invariant measure of a chain), khoảng cách biến phân toàn phần (total variation distance), ghép cặp (coupling), cân bằng chi tiết (detailed balance), xích khả nghịch (reversible chain), trạng thái hồi quy (recurrent state), tích phân Monte Carlo (Monte Carlo integration), ước lượng Monte Carlo (Monte Carlo estimator), bộ lấy mẫu loại bỏ (rejection sampler), bảng bí danh (alias table), bộ sinh số giả ngẫu nhiên (pseudorandom generator), hàm phân vị (quantile function), sai số chuẩn (standard error), khoảng tin cậy (confidence interval), martingale, bộ lọc (filtration), thời điểm dừng (stopping time), định lý ergodic cho xích Markov, độ trôi của hàm (drift of a function), tiêu chuẩn Foster-Lyapunov, thời gian trộn (mixing time), khe phổ (spectral gap), quá trình tái sinh (regenerative process), định lý giới hạn trung tâm cho xích Markov, chuyển động Brown, quá trình Poisson, phép nghiêng mũ (exponential tilting), entropy tương đối (relative entropy), vectơ Gauss (Gaussian vector), bổ đề Slutsky, định lý Berry-Esseen, phương pháp một bước (one-step method), bậc của phương pháp (order of a method), phân tích Cholesky, độ lệch (discrepancy, as in D4), tựa ngẫu nhiên (quasirandom). Words of volumes outside the closure that C13 writes in plain type keep the Vietnamese of their homes: giảm phương sai (variance reduction), lời nguyền của số chiều (curse of dimensionality), trung vị của các trung bình (median of means), khuếch tán Langevin (Langevin diffusion), phương pháp Störmer-Verlet, bất đẳng thức Harris, lõm loga (log-concave), lồi mạnh (strongly convex).

These words have no firm source and wait for a native reader (#2560): squeeze, ziggurat, defensive mixture, balance heuristic, digital net, scrambled net, component-by-component construction, split chain, atom of a chain, slice sampler, data augmentation, no-U-turn sampler, piecewise deterministic process, annealed importance sampling, pseudo-marginal chain.

Words that need a choice:

| English | Vietnamese |
|---|---|
| target (law, density); proposal | phân phối mục tiêu, mật độ mục tiêu; phân phối đề xuất, as in the Vietnamese pages of P1 |
| accept; reject; acceptance probability | chấp nhận; loại bỏ; xác suất chấp nhận |
| sampler; to sample | bộ lấy mẫu; lấy mẫu |
| quasi-Monte Carlo | tựa Monte Carlo, as tựa ngẫu nhiên |
| importance sampling; importance weight | lấy mẫu quan trọng; trọng số quan trọng |
| effective sample size | cỡ mẫu hiệu dụng |
| control variate; antithetic variates | biến điều khiển; biến đối nghịch, as in P1 |
| stratum, strata; stratified | tầng, các tầng; phân tầng, as mẫu phân tầng of S22 |
| small set; minorization condition | tập nhỏ, as in P4; điều kiện chặn dưới. Minorant is not used |
| drift condition; geometric ergodicity; uniform ergodicity | điều kiện trôi; tính ergodic hình học, as in P4; tính ergodic đều |
| Harris recurrent | hồi quy Harris |
| asymptotic variance (of a chain average) | phương sai tiệm cận |
| batch means | trung bình theo lô |
| scan (of a Gibbs sampler): systematic; random | quét tuần tự; quét ngẫu nhiên |
| filter (Kalman, particle); filtering distribution | bộ lọc Kalman; bộ lọc hạt; phân phối lọc. A filtration is also bộ lọc in P3, so a section of Chapter 10 that needs both writes bộ lọc các σ-đại số for the filtration at its first use |
| particle; resampling | hạt; lấy mẫu lại |
| multinomial, residual, systematic resampling | lấy mẫu lại đa thức; lấy mẫu lại phần dư; lấy mẫu lại hệ thống |
| tempering; annealing | tôi luyện; ủ. The two words keep apart as in English |
| leapfrog (map, integrator) | ánh xạ nhảy cóc; bước nhảy cóc |
| momentum (in HMC) | động lượng |
| unadjusted; Metropolis-adjusted | không hiệu chỉnh; hiệu chỉnh Metropolis |
| level (of a multilevel estimator); multilevel; multi-index | mức; đa mức; đa chỉ số |
| strong order; weak order | bậc mạnh; bậc yếu. Bậc của phương pháp of C1 stays for ODE methods |
| work-normalized variance | phương sai nhân chi phí |
| worst-case error | sai số xấu nhất |
| seed (of a generator) | hạt giống. A page that has particles writes hạt giống in full each time |
| "stated"; "open" | "chỉ phát biểu"; "còn mở" with the date |
| Monte Carlo, Metropolis, Hastings, Gibbs, Langevin, Hamilton, Kalman, Feynman, Kac, Harris, Doeblin, Nummelin, Peskun, Siegmund, Halton, Sobol', Koksma, Hlawka | the names as in the English text, without Vietnamese spelling |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | work-normalized variance; worst-case error of a rule; randomized quadrature rule; sequential stopping rule | phương sai nhân chi phí; sai số xấu nhất của quy tắc; quy tắc cầu phương ngẫu nhiên hóa; quy tắc dừng tuần tự |
| 2 | linear congruential generator; F₂-linear generator; counter-based generator | bộ sinh đồng dư tuyến tính; bộ sinh tuyến tính trên F₂; bộ sinh dựa trên bộ đếm |
| 2 | squeeze; ratio of uniforms; composition method; ziggurat method | hàm kẹp; phương pháp tỉ số các biến đều; phương pháp hợp thành; phương pháp ziggurat |
| 2 | uniform law on the sphere; Fisher-Yates shuffle | phân phối đều trên mặt cầu; phép xáo bài Fisher-Yates |
| 3 | antithetic variates; control variate; regression estimator; stratified estimator | biến đối nghịch; biến điều khiển; ước lượng hồi quy; ước lượng phân tầng |
| 3 | Neyman allocation; Latin hypercube sampling; conditional Monte Carlo; common random numbers | phân bổ Neyman; lấy mẫu siêu lập phương Latin; Monte Carlo có điều kiện; số ngẫu nhiên chung |
| 4 | importance weight; importance sampling estimator; optimal importance density; self-normalized importance sampling; effective sample size | trọng số quan trọng; ước lượng lấy mẫu quan trọng; mật độ quan trọng tối ưu; lấy mẫu quan trọng tự chuẩn hóa; cỡ mẫu hiệu dụng |
| 4 | bounded relative error; logarithmic efficiency; Siegmund's estimator; defensive mixture; multiple importance sampling | sai số tương đối bị chặn; hiệu quả lôgarit; ước lượng Siegmund; hỗn hợp phòng vệ; lấy mẫu quan trọng nhiều đề xuất |
| 5 | star discrepancy; L² discrepancy; variation in the sense of Hardy and Krause; Koksma-Hlawka inequality | độ lệch sao; độ lệch L²; biến phân theo nghĩa Hardy và Krause; bất đẳng thức Koksma-Hlawka |
| 5 | van der Corput sequence; Halton sequence; low-discrepancy sequence; digital net | dãy van der Corput; dãy Halton; dãy có độ lệch thấp; lưới chữ số |
| 5 | rank-1 lattice rule; component-by-component construction; randomized quasi-Monte Carlo; random shift; scrambled net | quy tắc dàn hạng 1; cách dựng từng thành phần; tựa Monte Carlo ngẫu nhiên hóa; phép dịch ngẫu nhiên; lưới xáo trộn |
| 6 | invariant measure of a kernel; φ-irreducible kernel; small set; minorization condition; split chain | độ đo bất biến của hạch; hạch φ-tối giản; tập nhỏ; điều kiện chặn dưới; xích tách |
| 6 | atom; regeneration time; Harris recurrent chain; ergodic theorem for Harris chains; Doeblin's condition | nguyên tử; thời điểm tái sinh; xích hồi quy Harris; định lý ergodic cho xích Harris; điều kiện Doeblin |
| 7 | proposal kernel; acceptance probability; Metropolis-Hastings chain; random walk Metropolis; independence sampler | hạch đề xuất; xác suất chấp nhận; xích Metropolis-Hastings; Metropolis bước ngẫu nhiên; bộ lấy mẫu độc lập |
| 7 | Gibbs sampler; systematic scan; random scan; data augmentation; slice sampler; Peskun order | bộ lấy mẫu Gibbs; quét tuần tự; quét ngẫu nhiên; bổ sung dữ liệu; bộ lấy mẫu lát cắt; thứ tự Peskun |
| 8 | geometric drift condition; weighted supremum norm; weighted total variation distance; geometric ergodicity; uniform ergodicity | điều kiện trôi hình học; chuẩn sup có trọng; khoảng cách biến phân toàn phần có trọng; tính ergodic hình học; tính ergodic đều |
| 8 | Poisson equation of a chain; martingale difference sequence; martingale central limit theorem; asymptotic variance of a chain average; batch means estimator | phương trình Poisson của xích; dãy hiệu martingale; định lý giới hạn trung tâm cho martingale; phương sai tiệm cận của trung bình theo xích; ước lượng trung bình theo lô |
| 9 | strongly log-concave density; unadjusted Langevin algorithm; synchronous coupling; Metropolis-adjusted Langevin algorithm | mật độ lõm loga mạnh; thuật toán Langevin không hiệu chỉnh; ghép cặp đồng bộ; thuật toán Langevin hiệu chỉnh Metropolis |
| 9 | Hamiltonian Monte Carlo; no-U-turn sampler; piecewise deterministic Markov process | Monte Carlo Hamilton; bộ lấy mẫu không quay đầu; quá trình Markov tất định từng khúc |
| 10 | state space model; hidden Markov model; Kalman filter; Feynman-Kac model; sequential importance sampling | mô hình không gian trạng thái; mô hình Markov ẩn; bộ lọc Kalman; mô hình Feynman-Kac; lấy mẫu quan trọng tuần tự |
| 10 | resampling scheme; multinomial resampling; residual resampling; systematic resampling; particle filter; bootstrap particle filter | lược đồ lấy mẫu lại; lấy mẫu lại đa thức; lấy mẫu lại phần dư; lấy mẫu lại hệ thống; bộ lọc hạt; bộ lọc hạt bootstrap |
| 10 | annealed importance sampling; SMC sampler; pseudo-marginal chain; particle MCMC | lấy mẫu quan trọng có ủ; bộ lấy mẫu SMC; xích giả biên; MCMC hạt |
| 11 | strong order of convergence; weak order of convergence; multilevel Monte Carlo estimator; complexity theorem of multilevel Monte Carlo | bậc hội tụ mạnh; bậc hội tụ yếu; ước lượng Monte Carlo đa mức; định lý độ phức tạp của Monte Carlo đa mức |
| 11 | randomized multilevel estimator; multi-index Monte Carlo | ước lượng đa mức ngẫu nhiên hóa; Monte Carlo đa chỉ số |

### 5.67 Game theory (C21)

These words were decided from the plan (docs/plan/104_c21.md) and compared with the registry and with Sections 5.5 (P3), 5.36 (F9), 5.54 (C17) and 5.57 (G26), and with the registry terms of C4, C17, D1, D5, D9, D11, D14, N4, P5, P7 and S8. They hold for the whole volume. The words of those volumes stay: trò chơi ma trận (matrix game), định lý minimax (minimax theorem), định lý minimax Sion, điểm yên ngựa (saddle point), điểm yên ngựa của hàm Lagrange, quy hoạch tuyến tính (linear program), định lý đối ngẫu của quy hoạch tuyến tính, đối ngẫu mạnh (strong duality), điều kiện bù (complementary slackness), phương pháp đơn hình (simplex method), bổ đề Farkas về nón, siêu phẳng tách (separating hyperplane), siêu phẳng tựa (supporting hyperplane), tập lồi (convex set), bao lồi (convex hull), tổ hợp lồi (convex combination), điểm cực biên (extreme point), đa diện lồi (polytope), tập đa diện (polyhedron), tựa lồi (quasiconvex), lõm (concave), đơn hình chuẩn (standard simplex), điểm bất động (fixed point), định lý điểm bất động Brouwer, ánh xạ co (contraction), định lý Shapley-Folkman, tập compact (compact set), hàm nửa liên tục dưới (lower semicontinuous function, C17), cặp ghép (matching), cặp ghép ổn định (stable matching), đồ thị hai phía (bipartite graph), họ Sperner, trò chơi tổ hợp (combinatorial game), đánh cắp chiến lược (strategy stealing), trò chơi Nim, trò chơi Maker-Breaker, trò chơi vô hạn (infinite game), chiến lược thắng (winning strategy), trò chơi xác định (determined game), định lý Gale-Stewart, trò chơi, người chơi, nước đi, ván, thế (game, player, move, play, position, as in Section 5.36), quy nạp lùi (backward induction, as in Section 5.36), lớp TFNP (D14), nghịch lý Condorcet (Condorcet paradox), định lý Arrow cho ba ứng viên (D9), quan hệ (relation), thứ tự toàn phần (total order), điểm cân bằng (equilibrium, as in N4, for a rest point of a flow), điểm cân bằng ổn định tiệm cận, hàm Lyapunov, độ đo xác suất (probability measure), xác suất có điều kiện (conditional probability), kỳ vọng (expectation), tiên nghiệm, hậu nghiệm (prior, posterior), xích Markov (Markov chain), phân phối dừng (stationary distribution), martingale, martingale trên (supermartingale), bất đẳng thức Azuma-Hoeffding, entropy tương đối (relative entropy), quy tắc minimax (minimax rule, P7), độ hối tiếc (regret, as in P5). Words of other volumes that C21 writes in plain type keep their Vietnamese: độ thỏa dụng (utility, Section 5.39), phép lặp điểm bất động (fixed point iteration, Section 5.10). Cân bằng Nash, which Section 5.39 already writes for the mean field games of P6, is now homed by C21 with the same words.

These words have no firm source and wait for a native reader (#2560): equalizing strategy, fictitious play, Kuhn cell, support enumeration, realization plan, one-shot deviation principle, trembling hand, centipede game, purification, global game, pooling equilibrium, grim trigger, enforceable payoff, self-generating set, concavification, swap regret, regret matching, approachability, imputation, marginal vector, nucleolus, top trading cycles, strategyproof, invasion barrier, replicator, endowment, gross substitutes, tâtonnement.

Words that need a choice:

| English | Vietnamese |
|---|---|
| game theory (the title of the volume) | Lý thuyết trò chơi |
| payoff; payoff function; payoff matrix | lợi ích; hàm lợi ích; ma trận lợi ích. Khoản chi trả of Section 5.39 (the payoff of an option) stays there and is not used here |
| utility (of a player, of a consumer); utility function | độ thỏa dụng; hàm thỏa dụng, as in Section 5.39. Lợi ích is kept for payoff, so that the two words never mix |
| strategy; pure, mixed | chiến lược; thuần, hỗn hợp. Chiến lược hỗn hợp is a probability vector on the pure strategies |
| profile (of strategies, of preferences) | bộ chiến lược; hồ sơ ưu tiên. Bộ chiến lược follows bộ (tuple); hồ sơ is kept for the votes of Chapter 10, where a profile is the list of all orders of the voters |
| support (of a mixed strategy); support enumeration | giá, as giá của hàm in analysis; liệt kê giá. Giá is also price in Chapter 12, so Chapter 4 writes giá của chiến lược at the first use in each section, and Chapter 12 writes giá or vectơ giá only for prices |
| best response; to respond | phản ứng tốt nhất; phản ứng |
| dominated, strictly, weakly | bị trội, ngặt, yếu. Bị trội keeps the passive sense: the strategy is beaten by another |
| correspondence; set-valued map | ánh xạ đa trị; hàm đa trị. Tương ứng stays for Galois correspondence and is not used for a set-valued map. C17 writes toán tử đa trị for a set-valued operator on a space; C21 keeps ánh xạ đa trị, since its correspondences go from one set of strategies to another |
| upper hemicontinuous; lower hemicontinuous | nửa liên tục trên theo Berge; nửa liên tục dưới theo Berge. Without "theo Berge" the words stay for a function, as in hàm nửa liên tục dưới of C17 |
| fixed point; approximate fixed point | điểm bất động; điểm bất động xấp xỉ. Điểm cố định is not used |
| equilibrium (of a game, of an economy); equilibrium (rest point of a flow) | cân bằng, as in cân bằng Nash and cân bằng Walras; điểm cân bằng, as in N4. A rest point of the replicator equation in Chapter 11 is điểm cân bằng, and a Nash equilibrium is cân bằng Nash, so the two keep apart |
| information set | tập thông tin, as in D5; each chapter writes tập thông tin của trò chơi at the first use, as the English text writes "information set of a game" |
| core (of a game, of an economy) | lõi; lõi của nền kinh tế. Phần lặp of S8 is a different thing and is never written lõi |
| characteristic function of a game | hàm đặc trưng của trò chơi, in full each time. Hàm đặc trưng alone stays for the characteristic function of P3 |
| type (of a player) | kiểu, with kiểu của người chơi at the first use. Kiểu of F4 and F7 (the type of a term) is far away and does not meet it |
| allocation; Pareto optimal | phân bổ; tối ưu Pareto. Phân phối is not used, since it is distribution in P1 and P3 |
| imputation | phương án chia hợp lý. Phân bổ is kept for the allocations of Chapter 12 |
| coalition; grand coalition | liên minh; liên minh lớn |
| player $i$; opponent | người chơi $i$; đối thủ |
| regret; external regret; swap regret | độ hối tiếc, as in P5; độ hối tiếc ngoài; độ hối tiếc hoán đổi |
| no-regret | không hối tiếc |
| approachable; approachability | tiếp cận được; tính tiếp cận được |
| multiplicative weights | trọng số nhân, a form of thuật toán Hedge |
| voter; candidate; alternative | cử tri; ứng viên, as in D9; phương án |
| strategyproof; to manipulate | chống thao túng; thao túng |
| preference; preference relation | ưu tiên; quan hệ ưu tiên. Thứ tự ưu tiên is written for a strict order of a voter |
| good (in an economy); price; consumer; firm | hàng hóa; giá; người tiêu dùng; hãng |
| demand; excess demand; supply | cầu; cầu dư; cung |
| endowment | lượng hàng ban đầu |
| tâtonnement | quá trình dò giá, with the French word in brackets at the first use |
| replicator; replicator dynamics | nhân bản; động lực nhân bản. Phương trình nhân bản is the term |
| population; fitness | quần thể; độ thích nghi |
| folk theorem | định lý dân gian, with "folk theorem" in brackets at the first use |
| prisoner's dilemma; hawk-dove game; rock, paper, scissors | thế lưỡng nan của người tù; trò chơi diều hâu-bồ câu; kéo, búa, bao |
| forms: strategic-form game; normal-form game; game tree; extensive-form game | trò chơi dạng chiến lược; trò chơi dạng chuẩn tắc; cây trò chơi; trò chơi dạng mở rộng |
| forms: exact potential; approximate Nash equilibrium; trembling-hand perfect equilibrium | thế năng chính xác; cân bằng Nash xấp xỉ; cân bằng hoàn hảo bàn tay run |
| forms: coalitional game; game with transferable utility; bankruptcy problem | trò chơi liên minh; trò chơi có thỏa dụng chuyển nhượng được; bài toán phá sản |
| forms: ESS; cav u; competitive equilibrium; social equilibrium | ESS; cav u; cân bằng cạnh tranh; cân bằng xã hội |
| END-OF-LINE; PPAD | bài toán END-OF-LINE; lớp PPAD. The names stay in capitals |
| "stated"; "open" | "chỉ phát biểu"; "còn mở" with the date |
| Nash, Kakutani, Brouwer, Sperner, Lemke, Howson, Kuhn, Selten, Harsanyi, Aumann, Shapley, Shubik, Bondareva, Kalai, Smorodinsky, Blackwell, Hedge, Condorcet, Borda, Kemeny, Arrow, Gibbard, Satterthwaite, Walras, Debreu, Edgeworth, Pareto, Fisher, Eisenberg, Gale, Blotto | the names as in the English text, without Vietnamese spelling. Colonel Blotto is trò chơi Đại tá Blotto |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | game in strategic form; bimatrix game; pure strategy; mixed extension; strategy profile | trò chơi dạng chiến lược; trò chơi hai ma trận; chiến lược thuần; mở rộng hỗn hợp; bộ chiến lược |
| 1 | best response; strictly dominated strategy; weakly dominated strategy; never-best response | phản ứng tốt nhất; chiến lược bị trội ngặt; chiến lược bị trội yếu; chiến lược không bao giờ là phản ứng tốt nhất |
| 1 | iterated elimination of strictly dominated strategies; Nash equilibrium; prisoner's dilemma; potential game | loại bỏ lặp các chiến lược bị trội ngặt; cân bằng Nash; thế lưỡng nan của người tù; trò chơi thế năng |
| 1 | congestion game; Braess's paradox; Cournot competition; rationalizable strategy | trò chơi tắc nghẽn; nghịch lý Braess; cạnh tranh Cournot; chiến lược hợp lý hóa được |
| 2 | zero-sum game; saddle point of a game; lower value; upper value; value of a game | trò chơi tổng bằng không; điểm yên ngựa của trò chơi; giá trị dưới; giá trị trên; giá trị của trò chơi |
| 2 | optimal strategy; equalizing strategy; game on the square; stochastic game | chiến lược tối ưu; chiến lược san bằng; trò chơi trên hình vuông; trò chơi ngẫu nhiên |
| 2 | Shapley operator; stationary strategy; fictitious play; Colonel Blotto game | toán tử Shapley; chiến lược dừng; chơi giả tưởng; trò chơi Đại tá Blotto |
| 3 | Nash map; Sperner labeling; Kuhn cell; fully labeled cell; Nash's theorem | ánh xạ Nash; phép gán nhãn Sperner; ô Kuhn; ô đủ nhãn; định lý Nash |
| 3 | symmetric game; correspondence; closed graph; upper hemicontinuous; lower hemicontinuous | trò chơi đối xứng; ánh xạ đa trị; đồ thị đóng; nửa liên tục trên theo Berge; nửa liên tục dưới theo Berge |
| 3 | best-response correspondence; maximum theorem; Kakutani's fixed point theorem; concave game; approximate fixed point | ánh xạ phản ứng tốt nhất; định lý cực đại; định lý điểm bất động Kakutani; trò chơi lõm; điểm bất động xấp xỉ |
| 4 | nondegenerate bimatrix game; support enumeration; best-response polytope; completely labeled pair | trò chơi hai ma trận không suy biến; liệt kê giá; đa diện phản ứng tốt nhất; cặp đủ nhãn |
| 4 | Lemke-Howson algorithm; END-OF-LINE; PPAD; ε-Nash equilibrium | thuật toán Lemke-Howson; bài toán END-OF-LINE; lớp PPAD; ε-cân bằng Nash |
| 5 | extensive game; terminal history; game with perfect information; backward induction; subgame | trò chơi dạng mở rộng; lịch sử kết thúc; trò chơi thông tin hoàn hảo; quy nạp lùi; trò chơi con |
| 5 | subgame perfect equilibrium; one-shot deviation principle; information set; perfect recall; behavior strategy | cân bằng hoàn hảo trò chơi con; nguyên lý lệch một bước; tập thông tin; nhớ hoàn hảo; chiến lược hành vi |
| 5 | Kuhn's theorem; sequence form; realization plan; bargaining by alternating offers | định lý Kuhn; dạng dãy; kế hoạch hiện thực hóa; mặc cả bằng đề nghị luân phiên |
| 5 | perfect equilibrium; sequential equilibrium; centipede game; ultimatum game | cân bằng hoàn hảo; cân bằng tuần tự; trò chơi con rết; trò chơi tối hậu thư |
| 6 | Bayesian game; type; common prior; Bayes-Nash equilibrium; knowledge operator | trò chơi Bayes; kiểu; tiên nghiệm chung; cân bằng Bayes-Nash; toán tử tri thức |
| 6 | common knowledge; agreement theorem; second-price auction; first-price auction; purification | tri thức chung; định lý đồng thuận; đấu giá giá thứ hai; đấu giá giá thứ nhất; phép làm thuần |
| 6 | global game; signaling game; perfect Bayesian equilibrium; separating equilibrium; pooling equilibrium | trò chơi toàn cục; trò chơi phát tín hiệu; cân bằng Bayes hoàn hảo; cân bằng tách; cân bằng gộp |
| 7 | repeated game; minmax payoff; individually rational payoff; feasible payoff; grim trigger | trò chơi lặp; lợi ích minmax; lợi ích hợp lý cá nhân; lợi ích khả thi; chiến lược trừng phạt vĩnh viễn |
| 7 | tit for tat; public randomization; folk theorem; enforceable payoff | ăn miếng trả miếng; ngẫu nhiên hóa công khai; định lý dân gian; lợi ích cưỡng chế được |
| 7 | self-generating set; game with incomplete information on one side; concavification; nonrevealing strategy | tập tự sinh; trò chơi thông tin không đầy đủ một phía; phép lõm hóa; chiến lược không tiết lộ |
| 8 | correlated equilibrium; coarse correlated equilibrium; external regret; swap regret; Hedge | cân bằng tương quan; cân bằng tương quan thô; độ hối tiếc ngoài; độ hối tiếc hoán đổi; thuật toán Hedge |
| 8 | no-regret algorithm; game with vector payoffs; approachable set; Blackwell's approachability theorem; regret matching | thuật toán không hối tiếc; trò chơi có lợi ích vectơ; tập tiếp cận được; định lý tiếp cận Blackwell; khớp hối tiếc |
| 9 | cooperative game; characteristic function of a game; imputation; core; balanced collection | trò chơi hợp tác; hàm đặc trưng của trò chơi; phương án chia hợp lý; lõi; họ cân bằng |
| 9 | Bondareva-Shapley theorem; convex game; marginal vector; Shapley value | định lý Bondareva-Shapley; trò chơi lồi; vectơ biên tế; giá trị Shapley |
| 9 | unanimity game; simple game; Shapley-Shubik index; nucleolus | trò chơi nhất trí; trò chơi đơn giản; chỉ số Shapley-Shubik; hạch nhân |
| 9 | estate problem; Nash bargaining solution; Kalai-Smorodinsky solution; assignment game | bài toán chia di sản; nghiệm mặc cả Nash; nghiệm Kalai-Smorodinsky; trò chơi phân công |
| 9 | housing market; top trading cycles; proportional division; envy-free division | thị trường nhà ở; các chu trình trao đổi hàng đầu; phân chia tỉ lệ; phân chia không ghen tị |
| 10 | preference profile; social welfare function; social choice function; majority rule; May's theorem | hồ sơ ưu tiên; hàm phúc lợi xã hội; hàm lựa chọn xã hội; quy tắc đa số; định lý May |
| 10 | plurality rule; Borda count; Condorcet winner; Kemeny's rule | quy tắc đa số tương đối; phương pháp đếm Borda; người thắng Condorcet; quy tắc Kemeny |
| 10 | independence of irrelevant alternatives; dictatorship; Arrow's impossibility theorem; single-peaked preferences | tính độc lập với các phương án không liên quan; chế độ độc tài; định lý bất khả Arrow; thứ tự ưu tiên một đỉnh |
| 10 | median voter theorem; strategyproof; Gibbard-Satterthwaite theorem; Condorcet's jury theorem | định lý cử tri trung vị; chống thao túng; định lý Gibbard-Satterthwaite; định lý bồi thẩm đoàn Condorcet |
| 11 | evolutionarily stable strategy; invasion barrier; replicator equation; folk theorem of evolutionary game theory; hawk-dove game | chiến lược ổn định tiến hóa; ngưỡng xâm nhập; phương trình nhân bản; định lý dân gian của lý thuyết trò chơi tiến hóa; trò chơi diều hâu-bồ câu |
| 11 | rock, paper, scissors; two-population replicator equation; fundamental theorem of natural selection; best response dynamics; Brown-von Neumann-Nash dynamics | kéo, búa, bao; phương trình nhân bản hai quần thể; định lý cơ bản của chọn lọc tự nhiên; động lực phản ứng tốt nhất; động lực Brown-von Neumann-Nash |
| 12 | exchange economy; endowment; preference relation; monotone preference; convex preference | nền kinh tế trao đổi; lượng hàng ban đầu; quan hệ ưu tiên; ưu tiên đơn điệu; ưu tiên lồi |
| 12 | locally nonsatiated preference; utility function; budget set; demand correspondence; excess demand | ưu tiên không bão hòa địa phương; hàm thỏa dụng; tập ngân sách; ánh xạ cầu; cầu dư |
| 12 | Walras's law; Walrasian equilibrium; Gale-Nikaido-Debreu lemma; Arrow-Debreu theorem | định luật Walras; cân bằng Walras; bổ đề Gale-Nikaido-Debreu; định lý Arrow-Debreu |
| 12 | production economy; abstract economy; Pareto optimal allocation; first welfare theorem | nền kinh tế có sản xuất; nền kinh tế trừu tượng; phân bổ tối ưu Pareto; định lý phúc lợi thứ nhất |
| 12 | second welfare theorem; core of an economy; gross substitutes; tâtonnement | định lý phúc lợi thứ hai; lõi của nền kinh tế; tính thay thế gộp; quá trình dò giá |
| 12 | Sonnenschein-Mantel-Debreu theorem; Fisher market; Eisenberg-Gale program; Edgeworth box | định lý Sonnenschein-Mantel-Debreu; thị trường Fisher; bài toán quy hoạch Eisenberg-Gale; hộp Edgeworth |

### 5.68 Mathematical biology (C23)

These words were decided from the plan `docs/plan/105_c23.md` before the first chapter, and compared with the registry and with the words of N4, N9, N10, N11, P1, P3, P4, D1 and C21 in this file. Words of those volumes stay: mô hình SIR, số sinh sản cơ bản, dịch bệnh, vật săn mồi, con mồi, quần thể, độ thích nghi, chu trình giới hạn, đường đẳng khuynh không, hàm Dulac, hiện tượng trễ, khóa pha, nghiệm Perron, ma trận nguyên thủy, quá trình phân nhánh, quá trình đổi mới, xích sinh tử, phân phối thiên lệch theo kích thước, dãy bậc, bùng nổ trong thời gian hữu hạn, nghiệm dưới, nghiệm trên, nguyên lý so sánh, điểm dị luân.

For many of these words no firm Vietnamese source was found when the plan was written, so they wait for a native reader (#2560). The most doubtful are rải rủi ro (bet hedging), sóng lan được kéo and sóng lan được đẩy (pulled front, pushed front), sự vượt ngưỡng (overshoot), phiêu bạt di truyền (genetic drift, with trôi dạt di truyền as the other form), phát tán (dispersal) and hệ dễ kích thích (excitable system).

Words that need a choice:

| English | Vietnamese |
|---|---|
| Mathematical Biology (title of C23) | Toán sinh học |
| population | quần thể, as in N9 and C21. Tổng thể of S13 is the statistical population and is not used here |
| population size; density | cỡ quần thể; mật độ |
| growth rate; per capita | tốc độ tăng trưởng; bình quân đầu cá thể |
| carrying capacity | sức chứa của môi trường, then sức chứa. Dung lượng of P5 and dung tích of S7 are not used |
| harvest; quota; effort; yield | khai thác; hạn ngạch; cường độ khai thác; sản lượng |
| delay equation; delay | phương trình có trễ; độ trễ. Hiện tượng trễ stays for hysteresis |
| extinction; to die out | tuyệt chủng, as in P1; bị tuyệt chủng |
| competitive; cooperative (system) | cạnh tranh; hợp tác |
| heteroclinic | dị luân, as in N10 |
| consumer; resource; break-even level | loài tiêu thụ; tài nguyên; mức hòa vốn. Người tiêu dùng of C21 is not used |
| age class; stage; survival rate; fertility | lớp tuổi; giai đoạn; tỉ lệ sống sót; độ mắn đẻ |
| elasticity; sensitivity | độ co giãn; độ nhạy |
| susceptible; susceptibility; infectious; removed | dễ nhiễm, as in P4; độ dễ nhiễm; đang lây nhiễm; đã loại khỏi quá trình lây. The letters S, I and R stay. Độ nhạy is the sensitivity of Chapter 3 |
| infected | đang nhiễm for a person in the class I now, as in P4; đã nhiễm for a person who caught the infection at some time |
| infection; transmission; contact | sự lây nhiễm; sự truyền bệnh; tiếp xúc |
| epidemic; endemic; outbreak | dịch bệnh; lưu hành địa phương; đợt bùng phát. Bùng nổ stays for blow-up |
| herd immunity; vaccination | miễn dịch cộng đồng; tiêm chủng |
| final size; attack rate | quy mô cuối cùng; tỉ lệ mắc |
| overshoot | sự vượt ngưỡng |
| generation interval; generation (in time) | khoảng thế hệ; thế hệ |
| next-generation matrix | ma trận thế hệ kế tiếp |
| configuration model; half-edge | mô hình cấu hình; nửa cạnh, as in D4 where it occurs |
| gene; allele; locus; genotype | gen; alen; lôcut; kiểu gen |
| haploid; diploid; heterozygote; homozygote | đơn bội; lưỡng bội; thể dị hợp; thể đồng hợp |
| selection; mutation; recombination; mating at random | chọn lọc; đột biến; tái tổ hợp; giao phối ngẫu nhiên |
| fitness; mean fitness | độ thích nghi, as in C21; độ thích nghi trung bình |
| genetic drift | phiêu bạt di truyền. Độ trôi of P4 is the drift of a function and is not used here |
| fixation; to be fixed | sự cố định; được cố định |
| neuron; membrane; axon; spike; to fire | nơron; màng; sợi trục; xung; phát xung |
| voltage; current; conductance; channel | điện áp; dòng điện; độ dẫn; kênh ion. Kênh alone stays for P5 |
| gating variable; refractory | biến cổng; trơ |
| relaxation oscillation | dao động hồi phục. Nới lỏng of the C volumes and thời gian hồi phục of P4 stay as they are |
| integrate-and-fire | tích phân và phát xung |
| reaction; diffusion; dispersal | phản ứng; khuếch tán; phát tán |
| patch; habitat; hostile surroundings | mảng môi trường sống; môi trường sống; vùng ngoài không sống được |
| pattern; stripes; spots | hoa văn, not mẫu, which is a sample in S13 and a pattern of symbols in D2; sọc; đốm |
| activator; inhibitor | chất hoạt hóa; chất ức chế |
| instability; wave number; wavelength; growth rate of a mode | tính mất ổn định; số sóng; bước sóng; tốc độ tăng của một mode |
| chemotaxis; cell; attractant | hóa hướng động; tế bào; chất dẫn dụ |
| mass; critical mass; collapse | khối lượng; khối lượng tới hạn; sự sụp đổ |
| travelling front; travelling wave; profile | sóng lan dạng bậc; sóng lan; biên dạng, as in N9 |
| pulled; pushed | được kéo; được đẩy |
| monostable; bistable | đơn ổn định; song ổn định |
| forms: reproduction number of a vaccinated population; quasi-stationary distribution | số sinh sản của quần thể đã tiêm chủng; phân phối tựa dừng |
| forms: canard; depolarization; resting state | canard; sự khử cực; trạng thái nghỉ |
| scaled model; scaled units | mô hình đã đổi thang đo; đơn vị đã đổi thang đo, never co giãn, which is elasticity in Chapter 3 |
| birth rate; death rate; jump rate of a chain | tốc độ sinh; tốc độ chết; tốc độ nhảy, as in P4; cường độ is the fishing effort (cường độ khai thác) or the rate of an exponential law |
| linear birth and death process | quá trình sinh tử tuyến tính |
| stock; recruitment | đàn cá; sự bổ sung con non |
| overshoot of the capacity (Chapter 1) | sự vượt quá sức chứa; vượt lên tới; sự vượt ngưỡng is only the epidemic overshoot of Chapter 4 |
| chemostat (Chapter 2) | bình nuôi cấy liên tục |
| open orthant; closed orthant | góc tọa độ mở; góc tọa độ đóng |
| hump (of the prey nullcline) | đỉnh |
| visit; waiting time, wait; arriving species; the species that the solution left | lượt ghé; thời gian chờ; loài đang đến; loài mà nghiệm đã rời |
| trapping of the velocity; eventually monotone | nhốt vận tốc; đơn điệu từ một thời điểm trở đi |
| trophic exploitation | khai thác giữa các bậc dinh dưỡng |
| replicator equation | phương trình nhân bản, as in C21 |
| basin of attraction; node; focus | miền hút, as in N4, not lưu vực; điểm nút; điểm tiêu |
| founder of a colony; line of a founder | cá thể gốc; dòng dõi |
| "stated"; "open" | "chỉ phát biểu"; "còn mở" with the date |
| Paramecium, Drosophila, Dictyostelium and other species | the Latin names in italics as in the English text |
| Malthus, Verhulst, Allee, Ricker, Beverton, Holt, Hutchinson, Wright, Lotka, Volterra, Gause, Rosenzweig, MacArthur, May, Leonard, Leslie, Euler, Kermack, McKendrick, Sellke, Bartlett, Hardy, Weinberg, Fisher, Haldane, Moran, Kimura, Kingman, Hodgkin, Huxley, FitzHugh, Nagumo, Turing, Schnakenberg, Keller, Segel, Kolmogorov, Petrovsky, Piskunov, Skellam, McKean, Bramson | the names as in the English text, without Vietnamese spelling |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | per capita growth rate; carrying capacity; Allee effect; maximum sustainable yield | tốc độ tăng trưởng bình quân đầu cá thể; sức chứa của môi trường; hiệu ứng Allee; sản lượng bền vững tối đa |
| 1 | Ricker map; Beverton-Holt map; Hutchinson's delay equation; demographic stochasticity | ánh xạ Ricker; ánh xạ Beverton-Holt; phương trình có trễ Hutchinson; tính ngẫu nhiên nhân khẩu học |
| 2 | Lotka-Volterra competition model; competitive exclusion; competitive system; cooperative system; functional response | mô hình cạnh tranh Lotka-Volterra; loại trừ cạnh tranh; hệ cạnh tranh; hệ hợp tác; đáp ứng chức năng |
| 2 | Rosenzweig-MacArthur model; paradox of enrichment; May-Leonard system; heteroclinic cycle | mô hình Rosenzweig-MacArthur; nghịch lý làm giàu; hệ May-Leonard; chu trình dị luân |
| 3 | Leslie matrix; Euler-Lotka equation; population projection matrix; stable age distribution; reproductive value | ma trận Leslie; phương trình Euler-Lotka; ma trận dự phóng quần thể; phân bố tuổi ổn định; giá trị sinh sản |
| 3 | elasticity of a growth rate; maternity function; general relative entropy; bet hedging | độ co giãn của tốc độ tăng trưởng; hàm sinh sản theo tuổi; entropy tương đối tổng quát; rải rủi ro |
| 3 | net reproductive number; generation time; life table; life cycle graph; census; loggerhead turtle | số sinh sản thuần; thời gian thế hệ; bảng sống; đồ thị vòng đời; lần đếm; rùa quản đồng |
| 3 | spectral abscissa; Metzler matrix; force of selection; stochastic growth rate; seed bank; dormancy of seeds | hoành độ phổ; ma trận Metzler; lực chọn lọc; tốc độ tăng trưởng ngẫu nhiên; ngân hàng hạt; sự ngủ nghỉ của hạt |
| 4 | final size equation; herd immunity threshold; generation interval; age-of-infection model | phương trình quy mô cuối cùng; ngưỡng miễn dịch cộng đồng; khoảng thế hệ; mô hình theo tuổi lây nhiễm |
| 4 | endemic equilibrium; next-generation matrix; epidemic overshoot | điểm cân bằng lưu hành; ma trận thế hệ kế tiếp; sự vượt ngưỡng của dịch bệnh |
| 4 | force of infection; the force added up over the time; incidence; coverage; efficacy; supersolution | lực lây nhiễm; lực lây nhiễm cộng dồn theo thời gian; tốc độ mới mắc; độ bao phủ tiêm chủng; hiệu lực; nghiệm trên, written "nếu $y$ là một nghiệm trên thì", since "mọi nghiệm trên $y$" reads as "on $y$" |
| 4 | active and careful people; exposure; infection fatality ratio; disease-induced herd immunity level | người năng động và người thận trọng; mức phơi nhiễm; tỉ lệ tử vong trên số người nhiễm; mức miễn dịch cộng đồng do dịch bệnh tạo ra |
| 5 | Sellke construction; standard stochastic epidemic; major outbreak; threshold theorem for epidemics | cách dựng Sellke; mô hình dịch bệnh ngẫu nhiên chuẩn; đợt bùng phát lớn; định lý ngưỡng cho dịch bệnh |
| 5 | density-dependent Markov chain; SIS model; critical community size | xích Markov phụ thuộc mật độ; mô hình SIS; cỡ cộng đồng tới hạn |
| 5 | bounded in probability; personal threshold; pressure of infection (the force of infection added up in the construction of Sellke) | bị chặn theo xác suất, as in 5.41; ngưỡng của một người; áp lực |
| 5 | the infection dies out; time to extinction (of the SIS chain); fade-out | sự lây nhiễm biến mất; thời gian đến khi sự lây nhiễm biến mất; sự biến mất tạm thời. Tuyệt chủng stays for the branching process |
| 5 | infectious time; latent time; layer; run (of a simulation); staircase | thời gian lây nhiễm; thời gian tiềm ẩn; tầng; lần chạy; bậc thang |
| 6 | friendship paradox; transmissibility along an edge; SIR model on a network | nghịch lý tình bạn; xác suất truyền bệnh qua một cạnh; mô hình SIR trên mạng |
| 6 | edge-based epidemic equation; SIS model on a graph; acquaintance vaccination | phương trình dịch bệnh theo cạnh; mô hình SIS trên đồ thị; tiêm chủng cho người quen |
| 7 | Hardy-Weinberg law; linkage disequilibrium; mean fitness; heterozygote advantage; mutation-selection balance | định luật Hardy-Weinberg; mất cân bằng liên kết; độ thích nghi trung bình; ưu thế của thể dị hợp; cân bằng đột biến và chọn lọc |
| 7 | genetic drift; Wright-Fisher model; effective population size; Moran model; fixation probability; coalescence time | phiêu bạt di truyền; mô hình Wright-Fisher; cỡ quần thể hiệu dụng; mô hình Moran; xác suất cố định; thời gian hợp nhất |
| 8 | Hodgkin-Huxley equations; FitzHugh-Nagumo equations; relaxation oscillation | hệ phương trình Hodgkin-Huxley; hệ phương trình FitzHugh-Nagumo; dao động hồi phục |
| 8 | excitable system; integrate-and-fire neuron; cable equation | hệ dễ kích thích; nơron tích phân và phát xung; phương trình cáp |
| 9 | reaction-diffusion system; critical patch size; invariant rectangle; homogenization by diffusion; evolution of slow dispersal | hệ phản ứng-khuếch tán; kích thước mảng tới hạn; hình chữ nhật bất biến; sự san đều do khuếch tán; sự tiến hóa của phát tán chậm |
| 10 | Turing instability; Turing pattern; activator-inhibitor system; Schnakenberg kinetics | tính mất ổn định Turing; hoa văn Turing; hệ hoạt hóa-ức chế; động học Schnakenberg |
| 11 | chemotaxis; Keller-Segel system; critical mass of the Keller-Segel system; chemotactic collapse | hóa hướng động; hệ Keller-Segel; khối lượng tới hạn của hệ Keller-Segel; sự sụp đổ do hóa hướng động |
| 12 | Fisher-KPP equation; travelling front; minimal wave speed; spreading speed; branching Brownian motion | phương trình Fisher-KPP; sóng lan dạng bậc; tốc độ sóng nhỏ nhất; tốc độ lan truyền; chuyển động Brown phân nhánh |
| 12 | bistable front; pulled front; pushed front; epidemic wave | sóng lan song ổn định; sóng lan được kéo; sóng lan được đẩy; sóng dịch bệnh |

### 5.69 Control theory (C24)

These words were decided from the plan `docs/plan/106_c24.md` before the first chapter, and compared with the registry and with the words of N4, N9, N10, P3, P4, P6, C4, C6, G4 and G16 in this file. Words of those volumes stay: lý thuyết điều khiển, tính điều khiển được, điều khiển chấp nhận được, phản hồi, trạng thái, thời hạn, chi phí tức thời, chi phí cuối, hàm giá trị, nguyên lý quy hoạch động, phương trình Hamilton-Jacobi-Bellman, định lý kiểm chứng, nghiệm nhớt, nghiệm dưới nhớt, nghiệm trên nhớt, nguyên lý so sánh, bộ điều chỉnh tuyến tính bậc hai, bộ lọc Kalman, hệ số Kalman, phần đổi mới, độ lợi, đáp ứng xung, đáp ứng tần số, nhiễu, hàm chắn, con lắc ngược, dòng của trường vectơ, móc, tính hoành.

For many of these words no firm Vietnamese source was found when the plan was written, so they wait for a native reader (#2560). The most doubtful are phương pháp cuốn chiếu (backstepping), biến phân kim (needle variation), đối trạng thái (costate), cung kỳ dị (singular arc), tính phát hiện được (detectability), độ lợi (gain, for the matrix K of a feedback) and phương pháp quay về (return method).

Words that need a choice:

| English | Vietnamese |
|---|---|
| Control Theory (title of C24) | Lý thuyết điều khiển |
| control (the function u); control value | điều khiển; giá trị điều khiển. Biến điều khiển is the control variate of P1 and is not used here |
| plant; controller | đối tượng điều khiển; bộ điều khiển. Người điều khiển of P6 is a person and is not used here |
| input; output | đầu vào; đầu ra |
| to steer x to y; reachable from | đưa x tới y; tới được từ |
| gain (of a feedback); gain margin; phase margin | độ lợi, as in C6; độ dự trữ biên độ; độ dự trữ pha. Phần lợi of the other volumes is not used |
| open loop; closed loop; loop | vòng hở; vòng kín; vòng |
| law (of a feedback); static; dynamic | luật điều khiển; tĩnh; động. Luật alone is not used, since a law of a random variable is phân phối |
| disturbance; noise | nhiễu tác động; nhiễu đo |
| delay | độ trễ |
| to stabilize; stabilizing | ổn định hóa; làm ổn định |
| observer; estimate; estimation error | bộ quan sát; ước lượng; sai số ước lượng |
| realization (of a transfer function) | thể hiện, as for the realization of a matrix. Hiện thực hóa stays for logic |
| transfer function | hàm truyền, as in C6 |
| test (Hautus) | tiêu chuẩn. Kiểm định is a statistical test |
| canonical form; decomposition | dạng chính tắc; phân tích |
| energy; swing-up | năng lượng; đưa con lắc lên |
| robust; margin | bền vững; độ dự trữ |
| safe set; safety filter; barrier | tập an toàn; bộ lọc an toàn; hàm chắn |
| regulator; tracking; set point | bộ điều chỉnh; bám theo; giá trị đặt |
| horizon; finite horizon; infinite horizon | thời hạn; thời hạn hữu hạn; thời hạn vô hạn |
| policy; model-free | chính sách; không cần mô hình |
| prediction; update; smoothing | dự báo; cập nhật; làm trơn |
| frequency domain; frequency; peak | miền tần số; tần số; đỉnh |
| maximum principle (of Pontryagin); maximum principle (for functions) | nguyên lý cực đại Pontryagin; nguyên lý cực đại, always with its name or its functions |
| extremal; normal; abnormal | đường cực trị; thường; bất thường |
| switch; switching curve; synthesis | sự chuyển mạch; đường cong chuyển mạch; bài toán tổng hợp điều khiển |
| crease (of a function) | nếp gấp |
| test function | hàm thử |
| grid; step | lưới; bước |
| drift (of a control system) | trường trôi. Độ trôi of P4 is the drift of a process |
| car; to park; to steer (a wheel) | xe; đỗ xe; đánh lái |
| string; rod; damper; hand | dây; thanh; bộ giảm chấn; bàn tay |
| forms: thrust; satellite; cruise control | lực đẩy; vệ tinh; điều khiển hành trình |
| mode (of a linear system); unstable mode | mode; mode không ổn định, as in 5.68. Mốt is the statistical mode, and dạng dao động suggests an oscillation |
| controllability matrix; observability matrix | ma trận của tính điều khiển được; ma trận của tính quan sát được |
| for almost every t; almost everywhere; within ε | với hầu hết mọi $t$; hầu khắp nơi; một khoảng nhỏ hơn ε |
| "stated"; "open" | "chỉ phát biểu"; "còn mở" with the date |
| Maxwell, Routh, Hurwitz, Kalman, Hautus, Luenberger, Ackermann, Heymann, Wonham, Lyapunov, LaSalle, Barbalat, Sontag, Artstein, Brockett, Nagumo, Riccati, Kleinman, Doyle, Nyquist, Bode, Zames, Pontryagin, Filippov, Bellman, Crandall, Lions, Chow, Rashevskii, Krener, Coron, Lebeau, Robbiano | the names as in the English text, without Vietnamese spelling |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | control system; admissible control; Carathéodory solution; endpoint map; linearized control system | hệ điều khiển; điều khiển chấp nhận được; nghiệm Carathéodory; ánh xạ điểm cuối; hệ điều khiển tuyến tính hóa |
| 1 | open-loop control; state feedback; closed-loop system; integral control | điều khiển vòng hở; phản hồi trạng thái; hệ vòng kín; điều khiển tích phân |
| 1 | Hurwitz polynomial; Hurwitz matrix; Routh-Hurwitz criterion; sampled-data system | đa thức Hurwitz; ma trận Hurwitz; tiêu chuẩn Routh-Hurwitz; hệ lấy mẫu |
| 2 | reachable set; controllability; controllability Gramian; Kalman rank condition | tập tới được; tính điều khiển được; ma trận Gram của tính điều khiển được; điều kiện hạng Kalman |
| 2 | Kalman decomposition; Hautus test; controller canonical form; null controllability | phân tích Kalman; tiêu chuẩn Hautus; dạng chính tắc điều khiển được; tính điều khiển được về không |
| 3 | observability; observability Gramian; unobservable subspace; duality of controllability and observability | tính quan sát được; ma trận Gram của tính quan sát được; không gian con không quan sát được; đối ngẫu giữa tính điều khiển được và tính quan sát được |
| 3 | observability inequality; detectability; minimal realization; Markov parameters; block Hankel matrix | bất đẳng thức quan sát; tính phát hiện được; thể hiện cực tiểu; tham số Markov; ma trận Hankel khối |
| 4 | pole placement; Ackermann's formula; Heymann's lemma; stabilizability; Luenberger observer | phép đặt cực điểm; công thức Ackermann; bổ đề Heymann; tính ổn định hóa được; bộ quan sát Luenberger |
| 4 | separation principle; dynamic output feedback; static output feedback; integral action | nguyên lý tách; phản hồi đầu ra động; phản hồi đầu ra tĩnh; tác động tích phân |
| 5 | global asymptotic stability; radially unbounded function; comparison function; Barbalat's lemma; exponential stability | tính ổn định tiệm cận toàn cục; hàm không bị chặn theo bán kính; hàm so sánh; bổ đề Barbalat; tính ổn định mũ |
| 5 | converse Lyapunov theorem; input-to-state stability; control Lyapunov function; small control property; Sontag's formula | định lý Lyapunov đảo; tính ổn định từ đầu vào tới trạng thái; hàm Lyapunov điều khiển; tính chất điều khiển nhỏ; công thức Sontag |
| 5 | backstepping; Brockett's condition; Nagumo's theorem; control barrier function | phương pháp cuốn chiếu; điều kiện Brockett; định lý Nagumo; hàm chắn điều khiển |
| 6 | matrix Riccati equation; Hamiltonian matrix; algebraic Riccati equation; stabilizing solution | phương trình Riccati ma trận; ma trận Hamilton; phương trình Riccati đại số; nghiệm ổn định hóa |
| 6 | Kleinman iteration; gain margin; policy gradient method | phép lặp Kleinman; độ dự trữ biên độ; phương pháp gradient chính sách |
| 7 | Kalman filter; Kalman gain; innovation process; LQG control; Kalman smoother; system identification | bộ lọc Kalman; hệ số Kalman; dãy phần đổi mới; điều khiển LQG; bộ làm trơn Kalman; nhận dạng hệ thống |
| 8 | internal stability; loop transfer function; sensitivity function; Nyquist plot; Nyquist criterion; phase margin | tính ổn định nội tại; hàm truyền của vòng; hàm độ nhạy; biểu đồ Nyquist; tiêu chuẩn Nyquist; độ dự trữ pha |
| 8 | H-infinity norm; bounded real lemma; L² gain; small gain theorem; H-infinity control | chuẩn H-vô cùng; bổ đề thực bị chặn; độ lợi L²; định lý độ lợi nhỏ; điều khiển H-vô cùng |
| 9 | Pontryagin maximum principle; costate; adjoint equation; transversality condition; needle variation; abnormal extremal | nguyên lý cực đại Pontryagin; đối trạng thái; phương trình liên hợp; điều kiện hoành; biến phân kim; đường cực trị bất thường |
| 9 | time-optimal control; bang-bang control; switching function; singular arc; Filippov's theorem | điều khiển tối ưu thời gian; điều khiển bang-bang; hàm chuyển mạch; cung kỳ dị; định lý Filippov |
| 10 | doubling of variables; semi-Lagrangian scheme; model predictive control | phương pháp nhân đôi biến; lược đồ nửa Lagrange; điều khiển dự báo theo mô hình |
| 11 | nonholonomic system; bracket-generating family; Krener's theorem; accessibility; small-time local controllability | hệ không holonom; họ sinh bằng móc; định lý Krener; tính tiếp cận được; tính điều khiển được địa phương trong thời gian ngắn |
| 11 | drift vector field; sub-Riemannian distance; nonholonomic integrator; return method | trường vectơ trôi; khoảng cách dưới Riemann; bộ tích phân không holonom; phương pháp quay về |
| 12 | boundary control; exact controllability; approximate controllability; Hilbert uniqueness method | điều khiển trên biên; tính điều khiển được chính xác; tính điều khiển được xấp xỉ; phương pháp duy nhất Hilbert |
| 12 | boundary damping; spectral inequality; Lebeau-Robbiano method | tắt dần trên biên; bất đẳng thức phổ; phương pháp Lebeau-Robbiano |

### 5.70 Matrix analysis (A17)

These words were decided from the plan `docs/plan/107_a17.md` before the first chapter, and compared with the registry and with the words of A1, A2, C1, C3, C5, C7, C17, D1, D2, D3, D7, G7, G16, G26, N7 and P8 in this file. Words of those volumes stay: trị riêng, giá trị kỳ dị, nửa xác định dương, ma trận ngẫu nhiên kép, tính đan xen, thứ tự Loewner, hàm đơn điệu toán tử, phần bù Schur, chuẩn Ky Fan k, chuẩn Schatten p, bất biến unita, hàm cỡ đối xứng, tỉ sai phân, miền giá trị số, đa thức hyperbolic, định lý Schur-Horn, định lý Davis-Kahan, định lý Lieb về tính lõm, cặp ghép, cờ, bảng Young nửa chuẩn and đồ thị giãn nở.

For many of these words no firm Vietnamese source was found when the plan was written, so they wait for a native reader (#2560). The most doubtful are phép giữ khối chéo (pinching), phép giãn unita (unitary dilation), tổ ong (hive), phép lát (paving), ma trận dao động (oscillatory matrix), dãy tần số Pólya (Pólya frequency sequence) and nâng bậc hai (2-lift).

Words that need a choice:

| English | Vietnamese |
|---|---|
| x is majorized by y; y majorizes x | x bị trội bởi y; y trội x. Tính trội is the relation, as in D7 |
| weakly; log (majorization) | yếu; theo lôgarit |
| partial sum; decreasing order | tổng riêng; thứ tự giảm dần |
| unitarily similar | đồng dạng unita |
| compression of a matrix to a subspace | phép nén của ma trận lên một không gian con. The matrix is ma trận nén |
| corner (of a matrix); principal submatrix | khối góc; ma trận con chính |
| to interlace; common interlacing | đan xen; đan xen chung |
| dilation | phép giãn. Phép vị tự is the dilation of geometry |
| gap; separation (of a spectrum) | khe; độ tách |
| sign change | lần đổi dấu |
| minor; principal minor; initial minor | định thức con; định thức con chính; định thức con đầu |
| network; source; sink; weight | mạng; đỉnh phát; đỉnh thu; trọng số |
| position (of a subspace) | vị trí |
| expected dimension; true dimension | số chiều kỳ vọng; số chiều thật. Neither is a mean value, and Chapter 10 says this |
| generic | tổng quát, as in G7 and G13 |
| slope; steepest subspace | độ dốc; không gian con dốc nhất. Hệ số góc stays for lines |
| border (of a hive) | biên |
| content (of a tableau); lattice word | nội dung; từ dàn |
| zero (of a polynomial) | nghiệm, as in A3 |
| real-rooted | chỉ có nghiệm thực |
| signing (of a graph) | cách gán dấu |
| barrier; above the zeros | hàm chắn; ở trên các nghiệm |
| partition (of a set of vectors) | cách chia |
| "stated"; "claim" | "chỉ phát biểu"; "được công bố nhưng chưa phản biện" with the date |
| Weyl, Courant, Fischer, Ky Fan, Wielandt, Lidskii, Horn, Mirsky, Birkhoff, Hall, Muirhead, Loewner, Choi, Kadison, Singer, Klyachko, Belkale, Knutson, Tao, Heilmann, Lieb, Marcus, Spielman, Srivastava | the names stay |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | unitary similarity; numerical radius; unitary dilation | tính đồng dạng unita; bán kính số; phép giãn unita |
| 1 | Specht's theorem; Toeplitz-Hausdorff theorem; von Neumann's inequality | định lý Specht; định lý Toeplitz-Hausdorff; bất đẳng thức von Neumann |
| 2 | Ky Fan's maximum principle; Wielandt's minimax principle; matrix compression; inverse interlacing | nguyên lý cực đại Ky Fan; nguyên lý minimax Wielandt; phép nén ma trận; bài toán đan xen ngược |
| 3 | majorization; weak majorization; log majorization | tính trội; tính trội yếu; tính trội theo lôgarit |
| 3 | T-transform; Schur-convex function; doubly substochastic matrix | phép biến đổi T; hàm lồi Schur; ma trận dưới ngẫu nhiên kép |
| 4 | pinching; Lidskii's theorem; unistochastic matrix | phép giữ khối chéo; định lý Lidskii; ma trận ngẫu nhiên unita |
| 5 | Fan's dominance theorem; von Neumann's trace inequality; Mirsky's theorem on singular values | định lý so sánh chuẩn của Fan; bất đẳng thức vết von Neumann; định lý Mirsky về giá trị kỳ dị |
| 5 | compound matrix; Weyl's majorant theorem; dual gauge function | ma trận phức hợp; định lý trội Weyl; hàm cỡ đối ngẫu |
| 6 | matching distance; Sylvester equation | khoảng cách ghép cặp; phương trình Sylvester |
| 6 | Hoffman-Wielandt theorem; separation of two parts of the spectrum | định lý Hoffman-Wielandt; độ tách giữa hai phần của phổ |
| 7 | Schur product; Schur product theorem; Oppenheim's inequality; Cauchy matrix | tích Schur; định lý tích Schur; bất đẳng thức Oppenheim; ma trận Cauchy |
| 7 | conditionally negative definite matrix; geometric mean of two matrices; parallel sum | ma trận xác định âm có điều kiện; trung bình nhân của hai ma trận; tổng song song |
| 7 | positive linear map; completely positive map; Choi matrix | ánh xạ tuyến tính dương; ánh xạ dương hoàn toàn; ma trận Choi |
| 8 | operator convex function; Loewner matrix; Loewner's theorem | hàm lồi toán tử; ma trận Loewner; định lý Loewner |
| 8 | Daleckii-Krein formula; operator Jensen inequality; derivative of a matrix function | công thức Daleckii-Krein; bất đẳng thức Jensen toán tử; đạo hàm của hàm ma trận |
| 9 | totally positive matrix; totally nonnegative matrix; oscillatory matrix | ma trận dương toàn phần; ma trận không âm toàn phần; ma trận dao động |
| 9 | variation diminishing property; Pólya frequency sequence; initial minor; planar network | tính chất giảm số lần đổi dấu; dãy tần số Pólya; định thức con đầu; mạng phẳng |
| 10 | Horn's problem; position of a subspace; expected dimension; intersecting tuple | bài toán Horn; vị trí của không gian con; số chiều kỳ vọng; bộ luôn giao nhau |
| 10 | Hersch-Zwahlen inequality; Klyachko's theorem | bất đẳng thức Hersch-Zwahlen; định lý Klyachko |
| 11 | Horn's inequalities; true dimension; Belkale's theorem; saturation theorem | các bất đẳng thức Horn; số chiều thật; định lý Belkale; định lý bão hòa |
| 11 | hive; rhombus inequality; Littlewood-Richardson coefficient; Littlewood-Richardson tableau | tổ ong; bất đẳng thức hình thoi; hệ số Littlewood-Richardson; bảng Littlewood-Richardson |
| 12 | common interlacing; interlacing family; real stable polynomial | đan xen chung; họ đan xen; đa thức ổn định thực |
| 12 | mixed characteristic polynomial; matching polynomial; 2-lift; Ramanujan graph | đa thức đặc trưng hỗn hợp; đa thức cặp ghép; nâng bậc hai; đồ thị Ramanujan |
| 13 | barrier function of a real stable polynomial; Marcus-Spielman-Srivastava theorem | hàm chắn của đa thức ổn định thực; định lý Marcus-Spielman-Srivastava |
| 13 | Weaver's conjecture; paving; Kadison-Singer problem | giả thuyết Weaver; phép lát; bài toán Kadison-Singer |

### 5.71 Incidence geometry and buildings (G25)

These words were decided from the plan `docs/plan/108_g25.md` before the first chapter, and compared with the registry and with the words of G2, A3, A5, A6, A7, A9, A14, A15, D1, D3, D5, G5, G7, G12, G17 and T4 in this file. Words of those volumes stay: hình học liên thuộc, ma trận liên thuộc, mặt phẳng xạ ảnh, cấp của mặt phẳng xạ ảnh, mặt phẳng Fano, đối ngẫu xạ ảnh, định lý Desargues, mặt phẳng Desargues, định lý Pappus, phép cộng tuyến, phép phối cảnh, tứ đỉnh toàn phần, mục tiêu xạ ảnh, cônic xạ ảnh, liên hợp điều hòa, vành chia, không gian cực, gần trường, cờ, nhóm Weyl, phép phản xạ đơn, đồ thị Coxeter, mặt bậc hai Klein, tích tự do hỗn hợp, miền cơ bản, chu vi vòng, từ rút gọn, định giá rời rạc.

For many of these words no firm Vietnamese source was found when the plan was written, so they wait for a native reader (#2560). The most doubtful are building (kept in English, as in A15), khung trải (spread of subspaces), căn hộ (apartment), phép elation (elation), phép vị tự xạ ảnh (homology), phép gập (retraction onto an apartment), phòng (chamber, beside buồng of A9) and tựa thể (quasifield).

Words that need a choice:

| English | Vietnamese |
|---|---|
| Incidence Geometry and Buildings (title of G25) | Hình học liên thuộc và building, as A15 has it |
| building | building, in roman type and without a plural s |
| chamber; panel; gallery | phòng; vách; dãy phòng. Buồng Weyl stays for the open cones of A9 |
| apartment | căn hộ |
| residue (in a building, of a point) | phần dư. Thặng dư stays for functions, and trường thặng dư for valuation rings |
| gate; retraction onto an apartment | cổng; phép gập lên một căn hộ. Phép co rút of topology is not used |
| thick; thin; weak | dày; mỏng; yếu |
| to lie on; to join; to meet | nằm trên; nối; cắt nhau |
| collinear points | điểm cộng tuyến |
| order (of a plane, of a polygon); order (of an element) | cấp; cấp, with the object named each time |
| axis; centre (of a collineation) | trục; tâm |
| elation; homology (of a plane) | phép elation; phép vị tự xạ ảnh. Đồng điều is homology of topology and is not used |
| involution | phép đối hợp |
| correlation (of a projective space); polarity | phép đối xạ; phép đối cực. Hệ số tương quan of P1 is another word |
| absolute point | điểm tuyệt đối |
| spread; regulus; ruling | khung trải; regulus; họ đường sinh |
| arc; oval; hyperoval; nucleus; tangent | cung; oval; siêu oval; hạch; tiếp tuyến |
| planar difference set; multiplier | tập hiệu phẳng; số nhân |
| singular subspace; maximal singular subspace | không gian con kỳ dị; không gian con kỳ dị tối đại |
| totally singular (for a form) | hoàn toàn kỳ dị |
| generalized polygon; quadrangle; hexagon; octagon | đa giác suy rộng; tứ giác suy rộng; lục giác suy rộng; bát giác suy rộng |
| ordinary polygon; opposite | đa giác thường; đối nhau |
| flag; full flag | cờ; cờ đầy đủ |
| exchange; deletion; braid move | trao đổi; xóa; phép biến đổi bện |
| length; reduced word; longest element | độ dài; từ rút gọn; phần tử dài nhất |
| end (of a tree); ray | đầu; tia, as in G17 |
| amalgam | tích tự do hỗn hợp, as in G5 |
| lattice (in K²) | dàn, as in T4. Lưới is not used |
| deck of cards; card; picture | bộ bài; lá bài; hình |
| schoolgirl; row; day | nữ sinh; hàng; ngày |
| Non-Desarguesian planes (title of Chapter 6) | mặt phẳng không Desargues; in the text also mặt phẳng không phải là mặt phẳng Desargues. Phi Desargues is not used |
| imaginary units of the octonions | đơn vị ảo; phần tử đơn vị stays for the identity element |
| "stated"; "open" | "chỉ phát biểu"; "còn mở" with the date |
| Desargues, Pappus, Moulton, Baer, Hessenberg, Veblen, Young, von Staudt, Birkhoff, von Neumann, Bruck, Ryser, Segre, Singer, Hall, Hughes, Moufang, Lenz, Barlotti, Klein, Higman, Cayley, Dickson, Feit, Coxeter, Tits, Matsumoto, Bruhat, Iwahori, Ihara, Nagao | the names as in the English text, without Vietnamese spelling |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | point-line geometry; partial linear space; linear space of points and lines; incidence graph; near-pencil | hình học điểm-đường; không gian tuyến tính bộ phận; không gian tuyến tính của điểm và đường; đồ thị liên thuộc; gần chùm |
| 1 | de Bruijn-Erdős theorem; free completion; confined configuration; subplane; Baer subplane | định lý de Bruijn-Erdős; bổ sung tự do; cấu hình khép; mặt phẳng con; mặt phẳng con Baer |
| 1 | central collineation; elation; homology of a plane | phép cộng tuyến có tâm; phép elation; phép vị tự xạ ảnh của mặt phẳng |
| 2 | (C, l)-transitive plane; Baer's theorem on centre and axis; kernel of the translation group; coordinatization theorem | mặt phẳng (C, l)-bắc cầu; định lý Baer về tâm và trục; hạt nhân của nhóm phép tịnh tiến; định lý tọa độ hóa |
| 2 | Pappian plane; Hessenberg's theorem; Fano's axiom | mặt phẳng Pappus; định lý Hessenberg; tiên đề Fano |
| 3 | synthetic projective space; Veblen-Young axiom; subspace of a synthetic projective space; Veblen-Young theorem | không gian xạ ảnh tổng hợp; tiên đề Veblen-Young; không gian con của không gian xạ ảnh tổng hợp; định lý Veblen-Young |
| 3 | spread of subspaces; central collineation of a space | khung trải gồm các không gian con; phép cộng tuyến có tâm của không gian |
| 4 | semilinear map; fundamental theorem of projective geometry; projective semilinear group; von Staudt's theorem | ánh xạ nửa tuyến tính; định lý cơ bản của hình học xạ ảnh; nhóm nửa tuyến tính xạ ảnh; định lý von Staudt |
| 4 | correlation of a projective space; polarity of a projective space; Birkhoff-von Neumann theorem on polarities | phép đối xạ của không gian xạ ảnh; phép đối cực của không gian xạ ảnh; định lý Birkhoff-von Neumann về phép đối cực |
| 5 | Bruck-Ryser theorem; absolute point; arc in a projective plane; oval in a projective plane; hyperoval; nucleus of an oval | định lý Bruck-Ryser; điểm tuyệt đối; cung trong mặt phẳng xạ ảnh; oval trong mặt phẳng xạ ảnh; siêu oval; hạch của oval |
| 5 | Segre's theorem on ovals; Singer cycle; planar difference set; code of a projective plane | định lý Segre về oval; chu trình Singer; tập hiệu phẳng; mã của mặt phẳng xạ ảnh |
| 6 | planar ternary ring; quasifield; translation plane; regulus; Hall plane; Hughes plane | vành tam phân phẳng; tựa thể; mặt phẳng tịnh tiến; regulus; mặt phẳng Hall; mặt phẳng Hughes |
| 6 | alternative division ring; Cayley-Dickson doubling; Moufang plane; Lenz-Barlotti classification | vành chia thay phiên; phép nhân đôi Cayley-Dickson; mặt phẳng Moufang; phân loại Lenz-Barlotti |
| 7 | axiomatic polar space; one-or-all axiom; singular subspace; rank of a polar space | không gian cực theo tiên đề; tiên đề một hoặc tất cả; không gian con kỳ dị; hạng của không gian cực |
| 7 | residue of a point; Klein correspondence; two families of maximal singular subspaces | phần dư của một điểm; tương ứng Klein; hai họ không gian con kỳ dị tối đại |
| 8 | generalized polygon; weak generalized polygon; opposite elements; order of a generalized polygon; generalized quadrangle | đa giác suy rộng; đa giác suy rộng yếu; các phần tử đối nhau; cấp của đa giác suy rộng; tứ giác suy rộng |
| 8 | Higman's inequality; free generalized polygon; split octonions; split Cayley hexagon; Moufang polygon | bất đẳng thức Higman; đa giác suy rộng tự do; các số octonion tách; lục giác Cayley tách; đa giác Moufang |
| 9 | Feit-Higman theorem; flag operator; flag algebra of a generalized polygon; double of a generalized polygon | định lý Feit-Higman; toán tử cờ; đại số cờ của đa giác suy rộng; bản nhân đôi của đa giác suy rộng |
| 10 | Coxeter group; Coxeter system; Coxeter matrix; length in a Coxeter group; geometric representation of a Coxeter group | nhóm Coxeter; hệ Coxeter; ma trận Coxeter; độ dài trong nhóm Coxeter; biểu diễn hình học của nhóm Coxeter |
| 10 | root of a Coxeter group; exchange condition; braid move; Tits's solution of the word problem | nghiệm của nhóm Coxeter; điều kiện trao đổi; phép biến đổi bện; lời giải của Tits cho bài toán từ |
| 10 | parabolic subgroup of a Coxeter group; chamber; chamber system | nhóm con parabolic của nhóm Coxeter; phòng; hệ phòng |
| 11 | building; Weyl distance; apartment; residue in a building; gate property | building; khoảng cách Weyl; căn hộ; phần dư trong building; tính chất cổng |
| 11 | retraction onto an apartment; BN-pair; Bruhat decomposition; strongly transitive action; spherical building | phép gập lên một căn hộ; cặp BN; phân tích Bruhat; tác động bắc cầu mạnh; building cầu |
| 12 | homothety class of lattices; Bruhat-Tits tree; Iwahori subgroup; end of a tree | lớp vị tự của các dàn; cây Bruhat-Tits; nhóm con Iwahori; đầu của một cây |
| 12 | action without inversions; amalgam from an edge; Ihara's theorem; Nagao's theorem | tác động không đảo cạnh; tích tự do hỗn hợp từ một cạnh; định lý Ihara; định lý Nagao |

### 5.72 Algebraic combinatorics (D6)

These words were decided from the plan `docs/plan/109_d6.md` before the first chapter, and compared with the registry and with the words of A8, D1, D2, D13, A5, F14 and G12 in this file. Words of those volumes stay: phân hoạch, biểu đồ Young, bảng Young, bảng Young chuẩn, bảng Young nửa chuẩn, thứ tự trội, số Kostka, quy tắc Young, độ dài móc, công thức độ dài móc, dải biên, quy tắc Murnaghan-Nakayama, môđun Specht, môđun hoán vị Young, phân hoạch phẳng, phép đối hợp đổi dấu, điểm giảm, chỉ số chính, chỉ số chu trình, hoán vị luân phiên, đa thức đối xứng, đa thức đối xứng sơ cấp, đa thức Schur, hàm tử Schur, đa thức sắc độ, mở rộng tuyến tính, dàn, không gian trọng, vectơ trọng cao nhất, mẫu Gelfand-Tsetlin.

For many of these words no firm Vietnamese source was found when the plan was written, so they wait for a native reader (#2560). The most doubtful are biểu đồ kích thích (excited diagram), phép plethysm (plethysm), điện tích của từ (charge), phép sơ tán (evacuation), phép nắn thẳng (rectification), từ dàn (lattice word), định thức luân phiên (alternant), dải băng (ribbon) and bàn tính của phân hoạch (abacus).

Words that need a choice:

| English | Vietnamese |
|---|---|
| Algebraic Combinatorics (title of D6) | Tổ hợp đại số |
| shape (of a tableau); skew; straight shape | hình dạng; lệch; hình dạng thẳng |
| cell; row; column; corner; inner corner | ô; hàng; cột; góc; góc trong |
| filling; entry; weight (of a tableau) | cách điền; số trong ô; trọng số. Trọng is the weight of a representation |
| content (of a cell) | số nội dung c(ô). Nội dung alone is the content of a polynomial in A4 and A7 |
| height (of a border strip); sign | chiều cao; dấu |
| containment of diagrams; to cover | sự chứa nhau của biểu đồ; phủ |
| up operator; down operator | toán tử lên; toán tử xuống |
| symmetric function; symmetric polynomial | hàm đối xứng (infinitely many variables); đa thức đối xứng |
| identity (of Cauchy, of Newton) | đẳng thức Cauchy; hằng đẳng thức Newton, as in A5 |
| commutant; bicommutant theorem | tâm hóa tử, as in A6; định lý tâm hóa tử kép cho đại số nửa đơn. The short form định lý tâm hóa tử kép is the theorem of A6 on central simple algebras |
| dual bases; adjoint (of a product) | hai cơ sở đối ngẫu; toán tử liên hợp |
| specialization | phép đặc biệt hóa |
| kernel (of Cauchy) | nhân Cauchy. Hạt nhân is the kernel of a homomorphism |
| shuffle (of words); overlapping shuffle | cách trộn hai từ; cách trộn có chồng. Cách tráo and phép xáo are for cards |
| ribbon | dải băng; the border strip stays dải biên |
| to insert; to bump; row insertion | chèn; đẩy ra; phép chèn theo hàng |
| two-line array | bảng hai dòng |
| reading word; row word; reverse reading word | từ đọc; từ theo hàng; từ đọc ngược |
| slide; hole; to rectify | bước trượt; lỗ trống; nắn thẳng |
| jeu de taquin | jeu de taquin, with trò xếp hình trượt at the first use |
| promotion; evacuation | phép thăng; phép sơ tán |
| Frobenius characteristic; character | ánh xạ đặc trưng Frobenius; đặc trưng. Đặc số is the characteristic of a field |
| bead; runner; abacus | hạt; thanh; bàn tính |
| core; quotient (of a partition) | lõi; thương |
| type (of a p-group); cotype | kiểu; kiểu của thương |
| ballot; candidate; vote | cuộc bầu cử; ứng cử viên; phiếu |
| tournament (of players) | giải đấu, as in D1 and D2 |
| plane partition in a box | phân hoạch phẳng trong hộp |
| proper colouring; acyclic orientation; sink | cách tô màu đúng; định hướng không chu trình; đỉnh chìm |
| saturated chain | xích bão hòa |
| saturation theorem (home A17) | định lý bão hòa |
| "stated"; "open" | "chỉ phát biểu"; "còn mở" with the date |
| Young, Schur, Frobenius, Kostka, Pieri, Jacobi, Trudi, Bender, Knuth, Hillman, Grassl, Naruse, Robinson, Schensted, Greene, Gessel, Fomin, Schützenberger, Lascoux, Littlewood, Richardson, Murnaghan, Nakayama, Kronecker, Foulkes, Howe, Hall, Macdonald, Stembridge, Knutson, Tao | the names as in the English text, without Vietnamese spelling |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | Young's lattice; skew diagram; skew tableau; horizontal strip; vertical strip | dàn Young; biểu đồ lệch; bảng Young lệch; dải ngang; dải dọc |
| 1 | Bender-Knuth involution; reverse plane partition; Hillman-Grassl correspondence; excited diagram | phép đối hợp Bender-Knuth; phân hoạch phẳng ngược; tương ứng Hillman-Grassl; biểu đồ kích thích |
| 2 | ring of symmetric functions; monomial symmetric function; elementary symmetric function; complete homogeneous symmetric function; power sum symmetric function | vành các hàm đối xứng; hàm đối xứng đơn thức; hàm đối xứng sơ cấp; hàm đối xứng thuần nhất đầy đủ; hàm đối xứng tổng lũy thừa |
| 2 | fundamental theorem of symmetric functions; omega involution; principal specialization; exponential specialization; plethysm | định lý cơ bản về hàm đối xứng; phép đối hợp omega; phép đặc biệt hóa chính; phép đặc biệt hóa mũ; phép plethysm |
| 3 | Hall inner product; Cauchy kernel; forgotten symmetric function; skewing operator; contingency table | tích trong Hall; nhân Cauchy; hàm đối xứng bị quên; toán tử làm lệch; bảng có tổng biên cho trước |
| 4 | Schur function; skew Schur function; alternant; bialternant formula; Cauchy determinant | hàm Schur; hàm Schur lệch; định thức luân phiên; công thức thương hai định thức luân phiên; định thức Cauchy |
| 4 | Cauchy identity; dual Cauchy identity; Pieri rule; Jacobi-Trudi formula; hook-content formula | đẳng thức Cauchy; đẳng thức Cauchy đối ngẫu; quy tắc Pieri; công thức Jacobi-Trudi; công thức móc và nội dung |
| 5 | quasisymmetric function; monomial quasisymmetric function; fundamental quasisymmetric function; P-partition; shuffle product | hàm tựa đối xứng; hàm tựa đối xứng đơn thức; hàm tựa đối xứng cơ bản; P-phân hoạch; tích trộn |
| 5 | descent of a standard tableau; standardization; ribbon Schur function; chromatic symmetric function | điểm giảm của bảng Young chuẩn; phép đưa về bảng chuẩn; hàm Schur dải băng; hàm đối xứng sắc độ |
| 6 | row insertion; recording tableau; Robinson-Schensted correspondence; RSK correspondence; dual RSK correspondence | phép chèn theo hàng; bảng ghi; tương ứng Robinson-Schensted; tương ứng RSK; tương ứng RSK đối ngẫu |
| 6 | growth diagram; reading word; Knuth equivalence; Greene's theorem | sơ đồ tăng trưởng; từ đọc; tương đương Knuth; định lý Greene |
| 7 | jeu de taquin; rectification; plactic monoid; product of tableaux; evacuation | jeu de taquin; phép nắn thẳng; vị nhóm plactic; tích các bảng Young; phép sơ tán |
| 8 | Frobenius characteristic; induction product; Frobenius character formula; skew character | ánh xạ đặc trưng Frobenius; tích cảm sinh; công thức đặc trưng Frobenius; đặc trưng lệch |
| 8 | Littlewood-Richardson coefficient; Kronecker coefficient; Foulkes's conjecture | hệ số Littlewood-Richardson; hệ số Kronecker; giả thuyết Foulkes |
| 9 | border-strip tableau; beta-set; abacus of a partition; k-core; k-quotient | bảng dải biên; tập beta; bàn tính của phân hoạch; k-lõi; k-thương |
| 10 | polynomial representation; rational representation; polynomial character; bicommutant theorem | biểu diễn đa thức; biểu diễn hữu tỉ; đặc trưng đa thức; định lý tâm hóa tử kép cho đại số nửa đơn |
| 10 | Schur-Weyl duality; Howe duality for GL_m × GL_k; interlacing partitions | đối ngẫu Schur-Weyl; đối ngẫu Howe cho GL_m × GL_k; hai phân hoạch xen kẽ |
| 11 | Hall-Littlewood polynomial; Kostka-Foulkes polynomial; charge | đa thức Hall-Littlewood; đa thức Kostka-Foulkes; điện tích của từ |
| 11 | type of a finite abelian p-group; Hall polynomial; Hall algebra | kiểu của p-nhóm abel hữu hạn; đa thức Hall; đại số Hall |
| 12 | lattice word; Littlewood-Richardson tableau; Littlewood-Richardson rule | từ dàn; bảng Littlewood-Richardson; quy tắc Littlewood-Richardson |

### 5.73 Characteristic classes (G11)

These words were decided from the plan `docs/plan/110_g11.md` before the first chapter, and compared with the registry and with the words of G4, G5, G8, G9, G12, G14, F10 and F11 in this file. Words of those volumes stay: phân thớ vectơ, phân thớ đường, hàm chuyển, đồng cấu phân thớ, lát cắt, phân thớ tầm thường, khả song, tổng Whitney, phân thớ kéo lùi, phân thớ pháp, phân thớ tiếp xúc, phân thớ tự nhiên (tautological), hàm dán (clutching), đa tạp Grassmann, đa tạp cờ, đa tạp Stiefel, phân thớ chính, lớp cơ bản, tích cup, tích cap, dạng giao, bất biến Hopf, công thức Künneth, định lý hệ số phổ dụng, liên thông, độ cong, liên thông phẳng, đồng nhất thức Bianchi, dạng Thom, không gian Thom, phép dựng Pontryagin-Thom, cobordism, cobordant, nhóm cobordism, vành cobordism, ký số, số Euler của phân thớ vectơ, tính hoành, lân cận ống, phép dìm, phép nhúng, mặt cầu đồng luân, cấu trúc hầu phức, nhóm spin.

These words have no firm Vietnamese source or are doubtful, and they wait for a native reader (#2560): phân thớ ảo (virtual bundle), phân thớ hiệu (difference bundle), dạng transgression (transgression form), dãy nhân tính (multiplicative sequence), ký hiệu của toán tử (symbol of an operator), thớ hóa (fibration), giống (genus with values in a ring).

Words that need a choice:

| English | Vietnamese |
|---|---|
| Characteristic Classes (title of G11) | Các lớp đặc trưng |
| characteristic class; characteristic number; character | lớp đặc trưng; số đặc trưng; đặc trưng. Đặc số is the characteristic of a field |
| Euler characteristic | đặc trưng Euler |
| base space; total space; fibre | không gian đáy; không gian toàn phần; thớ. A good base (Section 1.2) is đáy tốt, defined at its first use |
| fibre bundle; fibration; Serre fibration | phân thớ; thớ hóa; thớ hóa Serre. A bundle is never called thớ hóa |
| rank of a bundle; line bundle; complex line bundle | hạng; phân thớ đường, as in G4; phân thớ đường phức. G12 has once phân thớ đường thẳng for the same notion |
| subbundle; complement of a subbundle | phân thớ con; phân thớ bù |
| stable; stably trivial; stable range | ổn định; tầm thường ổn định; miền ổn định, as in F11 |
| section without zeros; zero of a section; zero section | lát cắt không triệt tiêu; không điểm của lát cắt; lát cắt không |
| to split off a line; a bundle splits | tách ra một phân thớ đường; phân thớ tách được |
| splitting map | ánh xạ chẻ, from nguyên lý chẻ in G14 |
| Chern root | nghiệm Chern. Nghiệm is also a root of a Lie group in G12 and a solution of an equation, and the text writes the full name where two of them occur |
| orientation; oriented; orientable | định hướng; có định hướng; định hướng được |
| real form of a complex bundle; conjugate bundle; complexification | phân thớ thực nền của phân thớ phức; phân thớ liên hợp; phức hóa. Dạng thực alone is the real form of a Lie group in G12 |
| connection; connected; (N − 1)-connected | liên thông; không gian liên thông; (N − 1)-liên thông. The text writes một liên thông trên E for a connection |
| curvature form; curvature matrix; flat bundle | dạng độ cong; ma trận độ cong; phân thớ phẳng |
| closed form; closed manifold; closed subset | dạng đóng; đa tạp đóng; tập đóng |
| cobordism; to bound (a manifold bounds) | cobordism; là biên của một đa tạp compact |
| signature; symbol; sign | ký số; ký hiệu; dấu. Chữ ký is not used for the signature |
| genus of a surface; genus (a ring homomorphism) | giống của mặt; giống, with giống nhân tính at the first use |
| index of an operator; index of a zero; index of a subgroup | chỉ số của toán tử; chỉ số của không điểm; chỉ số của nhóm con |
| kernel; cokernel | hạt nhân; đối hạt nhân |
| elliptic operator; elliptic curve | toán tử eliptic; đường cong eliptic |
| K-theory; K-group; reduced K-group | K-lý thuyết, as in A17; K-nhóm; K-nhóm rút gọn |
| suspension; wedge sum; smash product; cone | phép treo; tổng nêm; tích smash; nón. The first use of tích smash has the English word in brackets |
| weak equivalence; homotopy equivalence | tương đương đồng luân yếu; tương đương đồng luân |
| homotopy group; loop space; path space | nhóm đồng luân; không gian vòng; không gian đường |
| rational homology; torsion group; up to torsion | đồng điều hữu tỉ; nhóm xoắn; sai khác phần xoắn |
| Eilenberg-MacLane space; Steenrod square | không gian Eilenberg-MacLane; bình phương Steenrod |
| obstruction; obstruction cocycle | vật cản, as in G4 and G9; đối chu trình vật cản |
| hypersurface; complete intersection | siêu mặt; giao đầy đủ |
| cubic surface; quartic surface; quintic threefold | mặt bậc ba; mặt bậc bốn; đa tạp bậc năm ba chiều phức |
| spin manifold; spin structure; Dirac operator | đa tạp spin; cấu trúc spin; toán tử Dirac |
| heat equation; field theory | phương trình nhiệt; lý thuyết trường |
| transgression form | dạng transgression, as cobordism in G9. Siêu việt is transcendental |
| "stated"; "open" | "chỉ phát biểu"; "còn mở" with the date |
| Whitney, Stiefel, Chern, Pontryagin, Euler, Thom, Gysin, Leray, Hirsch, Schubert, Weil, Gauss, Bonnet, Hurewicz, Bott, Adams, Hopf, Hirzebruch, Todd, Rohlin, Novikov, Furuta, Atiyah, Singer, Milnor, Dold, Wall, Freed, Hopkins | the names as in the English text, without Vietnamese spelling |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | classifying space; universal vector bundle | không gian phân loại; phân thớ vectơ phổ dụng |
| 1 | classifying map of a bundle; Schubert symbol | ánh xạ phân loại của phân thớ; ký hiệu Schubert |
| 2 | characteristic class; Stiefel-Whitney class; Stiefel-Whitney number | lớp đặc trưng; lớp Stiefel-Whitney; số Stiefel-Whitney |
| 2 | Leray-Hirsch theorem; splitting principle | định lý Leray-Hirsch; nguyên lý chẻ |
| 3 | oriented vector bundle; Thom class; Thom isomorphism | phân thớ vectơ có định hướng; lớp Thom; đẳng cấu Thom |
| 3 | Euler class; Gysin sequence | lớp Euler; dãy Gysin |
| 4 | Chern class; Chern root; Chern number | lớp Chern; nghiệm Chern; số Chern |
| 5 | Pontryagin class; Pontryagin number | lớp Pontryagin; số Pontryagin |
| 6 | invariant polynomial; Chern-Weil homomorphism; Chern form | đa thức bất biến; đồng cấu Chern-Weil; dạng Chern |
| 6 | Pfaffian; Gauss-Bonnet-Chern theorem; transgression form | Pfaffian; định lý Gauss-Bonnet-Chern; dạng transgression |
| 7 | rational Hurewicz theorem; Thom's theorem on the oriented cobordism ring | định lý Hurewicz hữu tỉ; định lý Thom về vành cobordism có định hướng |
| 8 | topological K-theory; virtual bundle; stably equivalent bundles | K-lý thuyết tôpô; phân thớ ảo; các phân thớ tương đương ổn định |
| 8 | Chern character; difference bundle | đặc trưng Chern; phân thớ hiệu |
| 9 | Bott periodicity; Bott class | tính tuần hoàn Bott; lớp Bott |
| 9 | Adams operation; Hopf invariant one theorem | phép toán Adams; định lý bất biến Hopf bằng một |
| 10 | multiplicative sequence; genus of manifolds | dãy nhân tính; giống của đa tạp |
| 10 | L-genus; Â-genus; Todd class; Hirzebruch signature theorem | L-giống; Â-giống; lớp Todd; định lý ký số Hirzebruch |
| 11 | topological index; analytic index of an elliptic operator | chỉ số tôpô; chỉ số giải tích của toán tử eliptic |
| 11 | Atiyah-Singer index theorem | định lý chỉ số Atiyah-Singer |

### 5.74 Algebraic groups (A11)

These words were decided from the plan `docs/plan/111_a11.md` before the first chapter, and compared with the registry and with the words of A9, A10, A15, F14, G7, G12 and G13 in this file. Words of those volumes stay: lược đồ nhóm afin, lược đồ nhóm hằng, nhóm cộng tính, nhóm nhân tính, iđêan Hopf, đại số Hopf, đối tác động, hệ số ma trận, đối môđun chính quy, phần lũy đơn, phần nửa đơn, phần lũy linh, nghiệm, trọng, đối nghiệm, đối đặc trưng, nhóm các đặc trưng, hệ nghiệm, nhóm Weyl, thành phần đơn vị, biểu diễn phụ hợp, đa tạp cờ, cờ đầy đủ, không gian thuần nhất, xuyến tối đại (G12), biểu diễn cảm sinh, luật thuận nghịch Frobenius, đối đồng điều Galois, đẳng giống, chẻ ra (split), tách được (separable), phép hạ xuống, định lý Lang.

These words have no firm Vietnamese source or are doubtful, and they wait for a native reader (#2560): nhóm reductive (reductive group), bộ ghim (pinning), xoắn Frobenius (Frobenius twist), phép gấp (folding of a root system), nguyên lý liên kết (linkage principle), dữ liệu nghiệm có cơ sở (based root datum), xuyến phi đẳng hướng (anisotropic torus), phép hạn chế Weil (Weil restriction), tác động sao (star action), nhóm tựa chẻ ra (quasi-split group), dàn chấp nhận được (admissible lattice).

Words that need a choice:

| English | Vietnamese |
|---|---|
| Algebraic Groups (title of A11) | Nhóm đại số |
| linear algebraic group; algebraic group; group scheme | nhóm đại số tuyến tính; nhóm đại số; lược đồ nhóm. The text never writes lược đồ nhóm for a linear algebraic group |
| reductive; reduced | reductive, as in the texts that use nhóm reductive; rút gọn. A reduced root datum is dữ liệu nghiệm rút gọn, and a reduced ring is vành rút gọn |
| split (group, torus); separable (extension, morphism) | chẻ ra; tách được. A11 never writes tách for split |
| root (of a group); root of a polynomial; n-th root of unity | nghiệm; nghiệm của đa thức; căn bậc n của đơn vị. μ_n is nhóm các căn bậc n của đơn vị |
| radical (of a group); radical of an ideal | căn của nhóm; căn của iđêan. The text writes the full name where both occur |
| unipotent; nilpotent | lũy đơn; lũy linh |
| character; characteristic (of a field) | đặc trưng; đặc số |
| torus (algebraic); torus (topological, of N2 and G12) | xuyến, with xuyến đại số at the first use; xuyến tôpô where both occur |
| form (of a group); form (bilinear, quadratic) | dạng của nhóm; dạng song tuyến tính, dạng toàn phương |
| inner form; inner automorphism | dạng trong; tự đẳng cấu trong |
| cell; big cell | ô; ô lớn. Ô Bruhat is already in use |
| twist (Frobenius); torsion | xoắn Frobenius; xoắn. The text writes xoắn Frobenius in full each time |
| smooth (group scheme); smooth point | trơn; điểm trơn |
| kernel; Frobenius kernel | hạt nhân; hạt nhân Frobenius |
| morphism; Frobenius morphism | cấu xạ; cấu xạ Frobenius |
| homogeneous variety; homogeneous space | đa tạp thuần nhất; không gian thuần nhất |
| simply connected (group); adjoint (group) | đơn liên; phụ hợp. Đơn liên for a group is defined by its root datum, not by topology |
| pinning | bộ ghim |
| "stated"; "open" | "chỉ phát biểu"; "còn mở" with the date |
| Hopf, Cartier, Frobenius, Chevalley, Kolchin, Lie, Borel, Cartan, Weyl, Levi, Bruhat, Tits, Steinberg, Kostant, Rosenlicht, Burnside, Jantzen, Curtis, Kempf, Lusztig, Galois, Speiser, Lang, Langlands, Weil, Satake | the names as in the English text, without Vietnamese spelling |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | additive group; multiplicative group; group of n-th roots of unity | nhóm cộng tính; nhóm nhân tính; nhóm các căn bậc n của đơn vị |
| 1 | general linear group scheme; the group scheme α_p | lược đồ nhóm tuyến tính tổng quát; lược đồ nhóm α_p |
| 1 | Frobenius morphism of a group; Frobenius kernel | cấu xạ Frobenius của nhóm; hạt nhân Frobenius |
| 1 | Lie algebra of a group scheme; smooth group scheme | đại số Lie của lược đồ nhóm; lược đồ nhóm trơn |
| 1 | Cartier's theorem; Cartier duality | định lý Cartier; đối ngẫu Cartier |
| 2 | linear algebraic group; homomorphism of algebraic groups; rational module | nhóm đại số tuyến tính; đồng cấu nhóm đại số; môđun hữu tỉ |
| 2 | identity component; closed orbit lemma | thành phần đơn vị; bổ đề quỹ đạo đóng |
| 2 | Lie algebra of an algebraic group; adjoint representation of a group; separable morphism | đại số Lie của nhóm đại số; biểu diễn phụ hợp của nhóm; cấu xạ tách được |
| 3 | Jordan decomposition in an algebraic group; semisimple element; unipotent element | phân tích Jordan trong nhóm đại số; phần tử nửa đơn; phần tử lũy đơn |
| 3 | unipotent group; Kolchin's theorem; Burnside's theorem on matrix algebras | nhóm lũy đơn; định lý Kolchin; định lý Burnside về đại số ma trận |
| 4 | character of an algebraic group; torus; cocharacter; rigidity of tori | đặc trưng của nhóm đại số; xuyến; đối đặc trưng; tính cứng của xuyến |
| 5 | Chevalley's theorem on stabilizers; homogeneous variety; quotient G/H | định lý Chevalley về nhóm con ổn định; đa tạp thuần nhất; thương G/H |
| 5 | solvable algebraic group; theorem of Lie and Kolchin | nhóm đại số giải được; định lý Lie-Kolchin |
| 5 | Borel's fixed point theorem; theorem of Kostant and Rosenlicht | định lý điểm bất động Borel; định lý Kostant-Rosenlicht |
| 6 | Borel subgroup; parabolic subgroup; maximal torus; Cartan subgroup | nhóm con Borel; nhóm con parabolic; xuyến tối đại; nhóm con Cartan |
| 6 | Weyl group of G and T; normalizer theorem | nhóm Weyl của G đối với T; định lý chuẩn hóa tử |
| 6 | radical; unipotent radical; reductive group; semisimple group | căn; căn lũy đơn; nhóm reductive; nhóm nửa đơn |
| 7 | root datum; reduced root datum; dual root datum | dữ liệu nghiệm; dữ liệu nghiệm rút gọn; dữ liệu nghiệm đối ngẫu |
| 7 | based root datum; semisimple root datum; semisimple rank | dữ liệu nghiệm có cơ sở; dữ liệu nghiệm nửa đơn; hạng nửa đơn |
| 7 | root of a reductive group; root subgroup | nghiệm của nhóm reductive; nhóm con nghiệm |
| 8 | Bruhat decomposition of a reductive group; Bruhat cell; Bruhat order | phân tích Bruhat của nhóm reductive; ô Bruhat; thứ tự Bruhat |
| 8 | big cell; standard parabolic subgroup; Levi subgroup; Levi decomposition | ô lớn; nhóm con parabolic chuẩn; nhóm con Levi; phân tích Levi |
| 9 | pinning; Chevalley commutator formula; Steinberg presentation | bộ ghim; công thức hoán tử Chevalley; phép trình bày Steinberg |
| 9 | isomorphism theorem for reductive groups; isogeny of algebraic groups; central isogeny | định lý đẳng cấu cho nhóm reductive; đẳng giống của nhóm đại số; đẳng giống tâm |
| 9 | simply connected semisimple group; adjoint semisimple group; fundamental group of a reductive group | nhóm nửa đơn đơn liên; nhóm nửa đơn phụ hợp; nhóm cơ bản của nhóm reductive |
| 10 | Chevalley basis; cocycle on a root lattice; folding of a root system | cơ sở Chevalley; đối chu trình trên dàn nghiệm; phép gấp hệ nghiệm |
| 10 | Kostant ℤ-form; admissible lattice; Chevalley group | dạng ℤ của Kostant; dàn chấp nhận được; nhóm Chevalley |
| 10 | existence theorem for reductive groups | định lý tồn tại cho nhóm reductive |
| 11 | induced module of an algebraic group; Weyl module; Frobenius twist | môđun cảm sinh của nhóm đại số; môđun Weyl; xoắn Frobenius |
| 11 | restricted weight; Steinberg tensor product theorem; Steinberg module; linkage principle | trọng hạn chế; định lý tích tenxơ Steinberg; môđun Steinberg; nguyên lý liên kết |
| 12 | Galois descent for vector spaces; nonabelian Galois cohomology; Speiser's lemma | phép hạ xuống Galois cho không gian vectơ; đối đồng điều Galois không giao hoán; bổ đề Speiser |
| 12 | form of an algebraic group; inner form | dạng của nhóm đại số; dạng trong |
| 12 | split torus; anisotropic torus; Weil restriction | xuyến chẻ ra; xuyến phi đẳng hướng; phép hạn chế Weil |
| 12 | split reductive group; quasi-split group; star action of Galois | nhóm reductive chẻ ra; nhóm tựa chẻ ra; tác động sao của Galois |
| 12 | Lang's theorem; Langlands dual group; L-group | định lý Lang; nhóm đối ngẫu Langlands; nhóm L |

A11 Chapter 1 chose these words in the translation and the second reading. They are not registry concepts.

| English | Vietnamese |
|---|---|
| augmentation ideal | iđêan bổ sung |
| comorphism (of Frobenius) | đối cấu xạ |
| relative Frobenius | cấu xạ Frobenius tương đối |
| dual numbers; the ring k[ε] | các số đối ngẫu; vành các số đối ngẫu |
| fat point | điểm béo |
| derivation; derivation into k_e | phép suy dẫn, as in A9; G7 calls a derivation at a point phép đạo hàm tại điểm đó, and the text says so once |
| respects (a map, a structure) | tương thích với |
| preserves | bảo toàn |
| factorial ring | miền phân tích duy nhất |
| evaluation | phép lấy giá trị |
| antipode | ánh xạ đối cực |
| pullback; fibre | phép kéo lùi; thớ |
| affine algebraic group (of points) | nhóm đại số afin |
| reduced subgroup scheme | lược đồ nhóm con rút gọn |
| as groups; as algebras | với tư cách nhóm; với tư cách đại số |
| write X for Y | ký hiệu Y là X, or viết X để chỉ Y |
| occurs (every value occurs) | đạt được |
| Conventions (heading); What comes next (last section) | Quy ước; Tiếp theo là gì |
| plan of the proof | kế hoạch chứng minh |

A11 Chapter 2 chose these words in the translation and the second reading. The registry words commutator = hoán tử, commutator subgroup = nhóm con hoán tử, derived series = dãy dẫn xuất and symplectic transvection = phép co dịch symplectic hold in all of A11.

| English | Vietnamese |
|---|---|
| polar form (of a quadratic form) | dạng cực |
| radical line | đường thẳng căn |
| separably generated; purely inseparable | sinh tách được; hoàn toàn không tách được |
| nilpotent cone | nón lũy linh |
| homeomorphism | phép đồng phôi |
| word, letter (a product of maps) | từ, chữ cái |
| a translate (of a subset) | ảnh tịnh tiến |
| strict (chain); strictly increasing | ngặt; tăng ngặt |
| inclusion (of sets); inclusion map | bao hàm thức; phép nhúng |
| adjugate matrix | ma trận phụ hợp, always next to adj(g), so that it is not read as phụ hợp (adjoint) |
| the closure adds (a smaller orbit) | bao đóng có thêm |
| Give (an example, in a question) | Hãy nêu |

### 5.75 Homotopy theory (G10)

These words were decided from the plan `docs/plan/112_g10.md` before the first chapter, and compared with the registry and with the words of G1, G5, A10, F6, F11, G11 and G27 in this file. Words of those volumes stay: đồng luân, tương đương đồng luân, kiểu đồng luân, không gian co rút được, phép co rút biến dạng, tính chất mở rộng đồng luân, trụ ánh xạ, phép treo, nón, nhóm cơ bản, không gian phủ, phức CW, ô, đồng điều kỳ dị, đồng điều tế bào, đồng điều rút gọn, đồng cấu Hurewicz, định lý cắt bỏ, định lý hệ số phổ dụng, tích cup, công thức Künneth, bất biến Hopf, không gian thấu kính, tổng nêm, ánh xạ thương, dãy phổ, trang của một dãy phổ, cặp khớp, phức có lọc, đồng cấu Bockstein, lớp cản trở, hàm tử Ext, hàm tử Tor, phạm trù tam giác, tiền bó, bổ đề Yoneda, phép liên hợp, mở rộng Kan trái, phạm trù abel, dãy khớp, bổ đề năm, nhóm abel, điểm gốc, thớ, dãy thớ, thân, thân ổn định, miền ổn định, H-không gian, định lý treo Freudenthal, ánh xạ n-liên thông, phân thớ, thớ hóa, thớ hóa Serre, không gian đáy, không gian toàn phần, tích smash, tương đương đồng luân yếu, không gian vòng, không gian đường, không gian Eilenberg-MacLane, bình phương Steenrod, đa tạp Stiefel, dãy Gysin.

These words have no firm Vietnamese source or are doubtful, and they wait for a native reader (#2560): phép transgression (transgression), độ vượt (excess of a monomial), sừng (horn), tựa phạm trù (quasi-category), hệ phân tích yếu (weak factorization system), lập luận vật nhỏ (small object argument), vật đối thớ hóa được (cofibrant object), vật thớ hóa được (fibrant object), phổ con đối chung (cofinal subspectrum), k-bất biến (k-invariant).

Words that need a choice:

| English | Vietnamese |
|---|---|
| Homotopy Theory (title of G10) | Lý thuyết đồng luân |
| based space; based map; based homotopy | không gian có điểm gốc; ánh xạ bảo toàn điểm gốc, as in F11; đồng luân bảo toàn điểm gốc |
| free homotopy; free homotopy classes [X, Y] | đồng luân tự do; các lớp đồng luân tự do. The text never drops "bảo toàn điểm gốc" or "tự do" where both kinds occur |
| pointed set | tập có điểm gốc |
| relative homotopy group; pair; triad | nhóm đồng luân tương đối; cặp; bộ ba không gian |
| connecting map | ánh xạ nối; đồng cấu nối only where it is a homomorphism |
| action of π_1; orbit | tác động của π_1; quỹ đạo |
| n-connected (space, pair, map); n-connected cover | n-liên thông; phủ n-liên thông |
| reduced suspension; unreduced suspension; suspension homomorphism | phép treo rút gọn; phép treo không rút gọn; đồng cấu treo |
| X₊ | X thêm một điểm gốc rời |
| Eckmann-Hilton argument | lập luận Eckmann-Hilton |
| lift (noun); to lift | ánh xạ nâng; nâng |
| fibration; Hurewicz fibration; Kan fibration; principal fibration | thớ hóa; thớ hóa Hurewicz; thớ hóa Kan; thớ hóa chính. A fibre bundle is phân thớ and never thớ hóa, as in G11; phân thớ chính is a principal bundle |
| Hopf fibration, Hopf bundle | phân thớ Hopf, as phân thớ Hopf của các kiểu of F11 |
| homotopy fibre; fibre homotopy equivalence | thớ đồng luân; tương đương đồng luân theo thớ. Tương đương theo từng thớ of F11 is another notion |
| cofibration; cofibre; mapping cone; Puppe sequence | đối thớ hóa; đối thớ, as in F11; nón ánh xạ; dãy Puppe |
| transport along a path; monodromy action | vận chuyển dọc một đường, as in F11; tác động đơn đạo |
| homogeneous space; orthogonal, unitary, symplectic group | không gian thuần nhất; nhóm trực giao, nhóm unita, nhóm symplectic |
| weak homotopy equivalence; weak equivalence (in a model category) | tương đương đồng luân yếu; tương đương yếu |
| CW approximation; compression lemma | xấp xỉ CW; bổ đề nén |
| homotopy excision | cắt bỏ đồng luân |
| stable homotopy group | nhóm đồng luân ổn định |
| Ω-spectrum; spectrum (of spaces) | Ω-phổ; phổ. Phổ of an operator and phổ nguyên tố of a ring are other notions, and the text says "phổ các không gian" where they could meet |
| cohomology theory (reduced, unreduced); additivity axiom | lý thuyết đối đồng điều (rút gọn, không rút gọn); tiên đề cộng tính |
| representable; Brown representability theorem | biểu diễn được; định lý biểu diễn được Brown |
| Postnikov tower; stage of a tower | tháp Postnikov; tầng của tháp |
| obstruction; obstruction class; obstruction theory | vật cản, as in G4, G9 and G11; lớp cản trở, the registry form of A10; lý thuyết vật cản |
| local coefficient system; twisted coefficients | hệ hệ số địa phương; hệ số xoắn |
| edge map; transgression | ánh xạ cạnh; phép transgression, as dạng transgression of G11. Siêu việt is transcendental |
| Serre class of abelian groups; isomorphism mod 𝒞 | lớp Serre các nhóm abel; đẳng cấu theo modulo 𝒞 |
| cohomology operation; stable operation | phép toán đối đồng điều; phép toán ổn định |
| Cartan formula; Adem relation | công thức Cartan; hệ thức Adem |
| admissible monomial; excess | đơn thức chấp nhận được; độ vượt |
| Steenrod power | lũy thừa Steenrod |
| stem; stable stem; the 3-stem | thân; thân ổn định, as in F11; thân thứ ba |
| simplicial set; face map; degeneracy map; horn | tập đơn hình, as in F6; ánh xạ mặt; ánh xạ suy biến (các mặt, các suy biến of F6); sừng |
| geometric realization; singular simplicial set; nerve | hiện thực hình học, as in F6; phức kỳ dị, as the singular complex of F6, with tập đơn hình kỳ dị in brackets at its first use; thần kinh, as in F6 |
| left lifting property; right lifting property | tính chất nâng trái; tính chất nâng phải |
| model category; cofibrant; fibrant | phạm trù mô hình; đối thớ hóa được; thớ hóa được |
| homotopy category Ho(𝓜) | phạm trù đồng luân |
| compactly generated space; weak Hausdorff | không gian sinh compact; Hausdorff yếu |
| suspension spectrum; sphere spectrum | phổ treo; phổ mặt cầu |
| cofinal subspectrum | phổ con đối chung |
| Adams chart; Adams filtration; minimal resolution | biểu đồ Adams; lọc Adams; giải thức cực tiểu |
| "stated"; "open" | "chỉ phát biểu"; "còn mở" with the date |
| Hopf, Hurewicz, Whitehead, Freudenthal, Blakers, Massey, Eilenberg, MacLane, Brown, Postnikov, Moore, Serre, Wang, Leray, Steenrod, Adem, Cartan, Bockstein, Adams, Toda, James, Kan, Quillen, Puppe, Eckmann, Hilton, Milnor, Joyal, Lurie, Zeeman, Borel | the names as in the English text, without Vietnamese spelling |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | homotopy group; relative homotopy group; n-connected space | nhóm đồng luân; nhóm đồng luân tương đối; không gian n-liên thông |
| 1 | abelian space; loop space; reduced suspension | không gian abel; không gian vòng; phép treo rút gọn |
| 1 | smash product; H-space; Whitehead product | tích smash; H-không gian; tích Whitehead |
| 2 | Hurewicz fibration; Serre fibration; homotopy fibre | thớ hóa Hurewicz; thớ hóa Serre; thớ đồng luân |
| 2 | fibre homotopy equivalence; Hopf fibration; cofibration | tương đương đồng luân theo thớ; phân thớ Hopf; đối thớ hóa |
| 2 | mapping cone; Puppe sequence; principal fibration | nón ánh xạ; dãy Puppe; thớ hóa chính |
| 3 | weak homotopy equivalence; Whitehead's theorem; CW approximation | tương đương đồng luân yếu; định lý Whitehead; xấp xỉ CW |
| 3 | Blakers-Massey theorem; Freudenthal suspension theorem; stable homotopy group | định lý Blakers-Massey; định lý treo Freudenthal; nhóm đồng luân ổn định |
| 3 | Hurewicz theorem; relative Hurewicz theorem; Moore space | định lý Hurewicz; định lý Hurewicz tương đối; không gian Moore |
| 4 | Eilenberg-MacLane space; Ω-spectrum | không gian Eilenberg-MacLane; Ω-phổ |
| 4 | cohomology theory; Brown representability theorem | lý thuyết đối đồng điều; định lý biểu diễn được Brown |
| 5 | Postnikov tower; k-invariant; Whitehead tower | tháp Postnikov; k-bất biến; tháp Whitehead |
| 5 | Moore-Postnikov tower; n-connected map | tháp Moore-Postnikov; ánh xạ n-liên thông |
| 6 | local coefficient system; Serre spectral sequence; transgression | hệ hệ số địa phương; dãy phổ Serre; phép transgression |
| 6 | Wang sequence; Serre class of abelian groups | dãy Wang; lớp Serre các nhóm abel |
| 7 | cohomology operation; Steenrod square; Adem relations | phép toán đối đồng điều; bình phương Steenrod; các hệ thức Adem |
| 7 | Steenrod algebra; admissible monomial | đại số Steenrod; đơn thức chấp nhận được |
| 8 | Serre's theorem on homotopy groups of spheres | định lý Serre về các nhóm đồng luân của mặt cầu |
| 8 | stable stem; James construction | thân ổn định; phép dựng James |
| 9 | simplicial set; geometric realization; singular simplicial set | tập đơn hình; hiện thực hình học; phức kỳ dị |
| 9 | Kan complex; Kan fibration; nerve of a category | phức Kan; thớ hóa Kan; thần kinh của một phạm trù |
| 9 | quasi-category; weak factorization system; model category | tựa phạm trù; hệ phân tích yếu; phạm trù mô hình |
| 9 | small object argument; Quillen adjunction; Quillen equivalence | lập luận vật nhỏ; phép liên hợp Quillen; tương đương Quillen |
| 9 | Kan-Quillen model structure | cấu trúc mô hình Kan-Quillen |
| 10 | spectrum; CW spectrum; suspension spectrum | phổ; phổ CW; phổ treo |
| 10 | sphere spectrum; Eilenberg-MacLane spectrum; stable homotopy category | phổ mặt cầu; phổ Eilenberg-MacLane; phạm trù đồng luân ổn định |
| 11 | Adams spectral sequence; minimal resolution; Adams filtration | dãy phổ Adams; giải thức cực tiểu; lọc Adams |

### 5.76 Class field theory (T6)

These words were decided from the plan `docs/plan/113_t6.md` before the first chapter, and compared with the registry and with the words of T1, T2, T5, A5, A6, A10 and A11 in this file. Words of those volumes stay: đối đồng điều của nhóm, đối đồng điều Galois, môđun rời rạc, ánh xạ hạn chế, ánh xạ đối hạn chế, ánh xạ nâng từ nhóm thương, bổ đề Shapiro, môđun cảm sinh, môđun đối cảm sinh, tích cup, phần tử chuẩn, iđêan bổ sung, nhóm profinite, tôpô Krull, Định lý 90 của Hilbert, mở rộng Kummer, mở rộng Artin-Schreier, định lý Kronecker-Weber, đại số đơn tâm, đại số quaternion, tương đương Brauer, nhóm Brauer, đại số cyclic, tích chéo, trường địa phương, trường toàn cục, ký hiệu Hilbert, nhóm chuẩn, bất biến Hasse, phân nhánh hiền, nhóm phân nhánh, cách đánh số trên, hàm Herbrand, định lý Hasse-Arf, môđun Carlitz, định lý xấp xỉ yếu, chỗ của một trường số, dẫn tử, phần tử Frobenius, nhóm phân rã, nhóm quán tính, nhóm lớp iđêan, nhóm lớp hẹp, số lớp, phần tử S-khả nghịch, giống của một dạng, hàm zeta Dedekind, hàm L Dirichlet, mật độ Dirichlet, định lý Hasse-Minkowski, định lý mật độ Chebotarev, thặng dư lũy thừa, luật thuận nghịch bậc hai, đối ngẫu Pontryagin, đối ngẫu Cartier, chiều đối đồng điều, đặc trưng Euler.

These words have no firm Vietnamese source or are doubtful, and they wait for a native reader (#2560): thành hệ lớp (class formation), giải thức đầy đủ (complete resolution), môđun tầm thường về đối đồng điều (cohomologically trivial module), định lý giới hạn chuẩn (norm limitation theorem), chu kỳ của đại số (period of a central simple algebra), ký hiệu hiền (tame symbol), tích hạn chế (restricted product), công thức số lớp nhập nhằng (ambiguous class number formula), tháp trường lớp (class field tower).

Words that need a choice:

| English | Vietnamese |
|---|---|
| Class Field Theory (title of T6) | Lý thuyết trường lớp |
| class field; class field theory, local and global | trường lớp; lý thuyết trường lớp địa phương và toàn cục |
| Tate cohomology group $\hat H^q$; Tate's theorem on two adjacent degrees | nhóm đối đồng điều Tate; định lý Tate về hai bậc kề nhau |
| transfer (Verlagerung) of a group | đồng cấu chuyển, with (transfer) at the first use. Phép chuyển of A6 and ánh xạ đối hạn chế of A10 stay for their own maps |
| periodicity of cyclic cohomology | tính tuần hoàn chu kỳ $2$ |
| period; index (of a central simple algebra) | chu kỳ; chỉ số. Số mũ is not used for the period. Chỉ số of a subgroup stays chỉ số của nhóm con, and the text writes the full name where both occur |
| fundamental class (of a class formation) | lớp cơ bản của thành hệ lớp. Lớp cơ bản alone stays for the class of a manifold (G5) |
| reciprocity map; Artin map, local and global | ánh xạ thuận nghịch; ánh xạ Artin địa phương, ánh xạ Artin toàn cục |
| reciprocity law (local, Artin, Hilbert, power) | luật thuận nghịch, as in T1 and T5; công thức thuận nghịch stays for a formula of G6 |
| invariant map; local invariant | ánh xạ bất biến; bất biến địa phương. Nhóm bất biến of A10 stays for $M^G$ |
| split (algebra); split (prime); split completely | phân rã, as in A6 and T2; phân rã hoàn toàn. A10 and A11 keep chẻ ra for a split sequence and a split group |
| norm residue symbol | ký hiệu thặng dư chuẩn |
| modulus of a number field; ray modulo $\mathfrak m$ | môđun của một trường số, as in 5.21 (module and modulus are both môđun); the text writes "môđun $\mathfrak m$" and never "môđun" alone where a Galois module is near |
| ray class group; ray class field; ray class character | nhóm lớp tia; trường lớp tia; đặc trưng lớp tia |
| adele, idele (nouns) | adele, idele, without Vietnamese spelling, as in G7 (5.18) |
| formal group law; formal group; endomorphism of a formal group | luật nhóm hình thức; nhóm hình thức; tự đồng cấu của nhóm hình thức |
| torsion points (of a Lubin-Tate group) | các điểm xoắn |
| arithmetic Frobenius; geometric Frobenius | Frobenius số học; Frobenius hình học |
| genus field; genus (of a form) | trường giống; giống của một dạng, as in T2 |
| local norm; global norm; everywhere local norm | chuẩn địa phương; chuẩn toàn cục; chuẩn địa phương tại mọi chỗ |
| Tate-Shafarevich group $Ш$ of a Galois module | nhóm Tate-Shafarevich |
| "stated"; "open" | "chỉ phát biểu"; "còn mở" with the date |
| Artin, Tate, Herbrand, Hasse, Hilbert, Lubin, Nakayama, Chevalley, Hecke, Chebotarev, Golod, Shafarevich, Furtwängler, Albert, Brauer, Noether, Grunwald, Wang, Poitou, Cartier, Kronecker, Weber, Takagi | the names as in the English text, without Vietnamese spelling |

Terms that the plan homes, by chapter:

| Chapter | English | Vietnamese |
|---|---|---|
| 1 | Tate cohomology; complete resolution; normal basis theorem | đối đồng điều Tate; giải thức đầy đủ; định lý cơ sở chuẩn tắc |
| 1 | Herbrand quotient; cohomologically trivial module | thương Herbrand; môđun tầm thường về đối đồng điều |
| 2 | class formation; fundamental class of a class formation | thành hệ lớp; lớp cơ bản của thành hệ lớp |
| 2 | reciprocity map; norm limitation theorem | ánh xạ thuận nghịch; định lý giới hạn chuẩn |
| 3 | invariant map of a local field; cyclic algebra | ánh xạ bất biến của một trường địa phương; đại số cyclic |
| 3 | period and index of a central simple algebra | chu kỳ và chỉ số của một đại số đơn tâm |
| 4 | local Artin map; local reciprocity law | ánh xạ Artin địa phương; luật thuận nghịch địa phương |
| 4 | norm residue symbol; tame symbol | ký hiệu thặng dư chuẩn; ký hiệu hiền |
| 5 | formal group law; Lubin-Tate formal group; Lubin-Tate extension | luật nhóm hình thức; nhóm hình thức Lubin-Tate; mở rộng Lubin-Tate |
| 5 | local existence theorem; local Kronecker-Weber theorem | định lý tồn tại địa phương; định lý Kronecker-Weber địa phương |
| 5 | conductor of an abelian extension; conductor-discriminant formula | dẫn tử của một mở rộng abel; công thức dẫn tử-biệt thức |
| 6 | restricted product; adele ring; idele group; idele class group | tích hạn chế; vành adele; nhóm idele; nhóm lớp idele |
| 6 | strong approximation theorem; modulus of a number field; ray class group | định lý xấp xỉ mạnh; môđun của một trường số; nhóm lớp tia |
| 7 | Hasse norm theorem | định lý chuẩn Hasse |
| 8 | global Artin map; Artin reciprocity law; Artin symbol | ánh xạ Artin toàn cục; luật thuận nghịch Artin; ký hiệu Artin |
| 8 | Hilbert reciprocity law; power reciprocity law | luật thuận nghịch Hilbert; luật thuận nghịch lũy thừa |
| 9 | existence theorem of global class field theory; ray class field; Hilbert class field | định lý tồn tại của lý thuyết trường lớp toàn cục; trường lớp tia; trường lớp Hilbert |
| 9 | genus field; ambiguous class number formula | trường giống; công thức số lớp nhập nhằng |
| 9 | principal ideal theorem of class field theory; class field tower; Golod-Shafarevich inequality | định lý iđêan chính của lý thuyết trường lớp; tháp trường lớp; bất đẳng thức Golod-Shafarevich |
| 10 | ray class character; Hecke L-function of a ray class character | đặc trưng lớp tia; hàm L Hecke của một đặc trưng lớp tia |
| 11 | theorem of Albert, Brauer, Hasse and Noether; Grunwald-Wang theorem | định lý Albert-Brauer-Hasse-Noether; định lý Grunwald-Wang |
| 12 | cohomological dimension; Cartier dual of a finite Galois module | chiều đối đồng điều; môđun đối ngẫu Cartier của một môđun Galois hữu hạn |
| 12 | local Tate duality; Euler characteristic of a Galois module; Poitou-Tate sequence | đối ngẫu Tate địa phương; đặc trưng Euler của một môđun Galois; dãy Poitou-Tate |
