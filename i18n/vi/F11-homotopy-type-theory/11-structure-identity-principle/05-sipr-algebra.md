---
title: "Nhóm, thứ tự và các cấu trúc khác"
source: content/F11-homotopy-type-theory/11-structure-identity-principle/05-sipr-algebra.md
source_hash: "6614d47a"
translator: agent
reviewed_by: ""
---

Mục này áp dụng nguyên lý cho các cấu trúc của đại số và của thứ tự. Với các nhóm, kết quả là phát biểu của phần mở đầu: hai nhóm bằng nhau đúng khi chúng đẳng cấu, và một đường giữa chúng là một đẳng cấu. Mục này kết thúc với hai phép đếm mà cách nhìn đơn trị giải thích được.

## Nhóm

Ta dùng các cấu trúc nhóm $\mathrm{Grp}(X)$ và kiểu $\mathrm{Group}_{\mathcal{U}_i}$ của @ex:ntyp-groups. Một nhóm là một bộ $G = ((X, u), m, e, i, l)$ với tập nền $X$, phép nhân $m$, đơn vị $e$, phép lấy nghịch đảo $i$ và các luật $l$; để viết gọn, ta viết $G = (X, m)$. Với các nhóm $G = (X, m)$ và $G' = (Y, m')$, đặt
$$ (G \cong G') := \sum_{f : X \cong Y} \ \prod_{x, y : X} f(m(x, y)) = m'(f(x), f(y)), $$
trong đó $X \cong Y$ là kiểu các đẳng cấu của $\mathsf{Set}_i$. Một phần tử của kiểu này là một *đẳng cấu nhóm*. Nó là một song ánh tôn trọng phép nhân, như trong @def:grp-isomorphism.

::: corollary cor:sipr-groups (Các nhóm đẳng cấu thì bằng nhau) {lean="none: the statement needs univalence, which contradicts the proof irrelevant equality of Lean; Mathlib has MulEquiv for isomorphisms of groups; no tie in math3-lean yet"}
Với các nhóm $G, G' : \mathrm{Group}_{\mathcal{U}_i}$, có một tương đương
$$ (G = G') \simeq (G \cong G'), $$
và nó đưa $\mathrm{refl}_G$ tới ánh xạ đồng nhất của tập nền. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_i$.
:::

::: proof
Kế hoạch: biến $\mathrm{Grp}$ thành một khái niệm cấu trúc chuẩn trên $\mathsf{Set}_i$, áp dụng @cor:sipr-principle-sets, rồi bỏ điều kiện về $f^{-1}$.

Bước 1. Với $\alpha = (m, e, i, l) : \mathrm{Grp}(X)$, $\beta = (m', e', i', l') : \mathrm{Grp}(Y)$ và $f : X \to Y$, cho $H_{\alpha\beta}(f)$ là kiểu $\prod_{x, y} f(m(x, y)) = m'(f(x), f(y))$. Nó là một tích các kiểu đường trong tập hợp $Y$, nên là một mệnh đề theo phần 4 của @thm:ntyp-closure, với tính ngoại diên của hàm cho $\mathcal{U}_i$. Ánh xạ đồng nhất tôn trọng phép nhân, và ánh xạ hợp thành của các ánh xạ tôn trọng phép nhân cũng vậy, nhờ $\mathrm{ap}$ và phép nối đường.

Bước 2. Điều kiện chuẩn. Cho $\alpha, \beta : \mathrm{Grp}(X)$ với $H_{\alpha\beta}(\mathrm{id}_X)$, nghĩa là $m(x, y) = m'(x, y)$ với mọi $x, y$. Tính ngoại diên của hàm, dùng hai lần, cho $m = m'$. Với $m = m'$, các đơn vị trùng nhau:
$$ e = m'(e, e') = m(e, e') = e', $$
theo luật đơn vị phải của $e'$ và luật đơn vị trái của $e$. Các phép lấy nghịch đảo trùng nhau tại mỗi $x$:
$$ i(x) = m(i(x), m(x, i'(x))) = m(m(i(x), x), i'(x)) = m(e, i'(x)) = i'(x), $$
theo các luật của $e = e'$, tính kết hợp và các luật của $i$. Tính ngoại diên của hàm cho $i = i'$. Các luật tạo thành một mệnh đề, nên @prop:ntyp-subtype-paths và @thm:pths-sigma-paths cho $\alpha = \beta$. Vậy $(\mathrm{Grp}, H)$ là một khái niệm cấu trúc chuẩn, và $\mathsf{Str}_{(\mathrm{Grp}, H)}(\mathsf{Set}_i)$ có các vật là $\mathrm{Group}_{\mathcal{U}_i}$.

Bước 3. Theo @cor:sipr-principle-sets, với tiên đề cho $\mathcal{U}_i$,
$$ (G = G') \simeq \sum_{f : X \cong Y} H_{\alpha\beta}(f) \times H_{\beta\alpha}(f^{-1}). $$
Nếu $f$ tôn trọng phép nhân thì $f^{-1}$ cũng vậy:
$$ f^{-1}(m'(a, b)) = f^{-1}(m'(f(f^{-1} a), f(f^{-1} b))) = f^{-1}(f(m(f^{-1} a, f^{-1} b))) = m(f^{-1} a, f^{-1} b). $$
Vậy $H_{\alpha\beta}(f) \times H_{\beta\alpha}(f^{-1})$ và $H_{\alpha\beta}(f)$ là các mệnh đề với các ánh xạ theo cả hai chiều. Theo @lem:ntyp-logical-equivalence và phần 1 của @thm:eqvt-total, vế phải tương đương với $G \cong G'$. Mỗi bước đều giữ nguyên $f$, nên $\mathrm{refl}_G$ được đưa tới ánh xạ đồng nhất.
:::

Hệ quả này giữ lời hứa của @ex:ntyp-groups. Chứng minh của nó không thực sự dùng điều kiện về $f^{-1}$: với các nhóm, điều kiện đó tự động đúng. Có ba hệ quả đáng nêu ra.

1. *Chuyển tính chất.* Cho $Q : \mathrm{Group}_{\mathcal{U}_i} \to \mathcal{U}$ là một họ bất kỳ, chẳng hạn “$G$ là nhóm abel” hoặc “$G$ có một phần tử cấp 4”. Một đẳng cấu $\varphi : G \cong G'$ cho một đường $p : G = G'$, và $\mathrm{transport}^Q(p, -) : Q(G) \to Q(G')$ là một tương đương. Không cần chứng minh bằng tay rằng $Q$ tôn trọng các đẳng cấu.
2. *Các vòng.* Với $G' := G$, hệ quả cho $(G = G) \simeq \mathrm{Aut}(G)$, kiểu các tự đẳng cấu của $G$. Tương đương này là $\mathrm{idtoiso}$ của tiền phạm trù các nhóm, theo Bước 4 của chứng minh @thm:sipr-principle. Phép nối các vòng ứng với phép hợp thành theo thứ tự ngược lại, theo phần 1 của @lem:sipr-idtoiso-laws.
3. *Phần mở đầu.* Các bảng $T_1$ và $T_2$ của @fig:sipr-tables bằng nhau như các nhóm, dọc theo đẳng cấu $0 \mapsto 1$, $1 \mapsto i$, $2 \mapsto -1$, $3 \mapsto -i$, và dọc theo một đẳng cấu nữa. Đây là hai phần tử của $T_1 = T_2$, vì $\mathrm{Aut}(\mathbb{Z}/4)$ có hai phần tử (@prop:hom-aut-cyclic, với $U(4) = \{1, 3\}$).

## Các cấu trúc khác

Cùng một khuôn mẫu cho thêm nhiều phạm trù đơn trị. Trong mỗi trường hợp, ta nêu $P$ và $H$, và nói điều kiện chuẩn đến từ đâu.

::: example ex:sipr-more-structures (Magma, vị nhóm, tập sắp thứ tự bộ phận và không gian)
1. *Magma.* Một **magma** là một tập hợp $X$ cùng với một phép toán hai ngôi, tức là một phần tử của $P(X) := X \to X \to X$. Cho $H(f)$ nói rằng $f$ tôn trọng phép toán. Điều kiện chuẩn là tính ngoại diên của hàm, dùng hai lần. Như với các nhóm, $f^{-1}$ tôn trọng phép toán khi $f$ tôn trọng nó. Vậy hai magma bằng nhau đúng khi chúng đẳng cấu.
2. *Vị nhóm.* $P(X)$ gồm một phép toán, một đơn vị và các luật của một vị nhóm, và $H(f)$ nói rằng $f$ tôn trọng phép toán và đơn vị. Chứng minh cho các nhóm vẫn đúng khi không có phép lấy nghịch đảo.
3. *Tập sắp thứ tự bộ phận.* $P(X)$ gồm một quan hệ $\le$ nhận giá trị trong các mệnh đề của $\mathcal{U}_i$ và ba luật của một thứ tự bộ phận (@def:partial-order). Cho $H(f)$ là $\prod_{x, y} (x \le y) \to (f(x) \le' f(y))$. Nếu $H_{\alpha\beta}(\mathrm{id})$ và $H_{\beta\alpha}(\mathrm{id})$ đúng thì $x \le y$ và $x \le' y$ là các mệnh đề với các ánh xạ theo cả hai chiều. Tính ngoại diên của mệnh đề (@prop:ntyp-prop-extensionality) cho một đường $(x \le y) = (x \le' y)$ trong $\mathrm{hProp}_{\mathcal{U}_i}$ với mọi $x, y$. Kiểu này nằm trong $\mathcal{U}_{i+1}$, nên tính ngoại diên của hàm cho $\mathcal{U}_{i+1}$ cho $\le \, = \, \le'$. Các luật là các mệnh đề. Vậy điều kiện này dùng các tiên đề đơn trị cho $\mathcal{U}_i$ và $\mathcal{U}_{i+1}$. Kiểu $P(X)$ nằm trong $\mathcal{U}_{i+1}$, và nó là một tập hợp theo @thm:ntyp-type-of-types và @thm:ntyp-closure.
4. *Không gian tôpô.* $P(X)$ gồm một ánh xạ $(X \to \mathrm{hProp}_{\mathcal{U}_i}) \to \mathrm{hProp}_{\mathcal{U}_i}$ cho biết những tập con nào là mở. Các tập con mở đóng kín với các phép giao hữu hạn và với các phép hợp của các họ có chỉ số là các kiểu của $\mathcal{U}_i$. Vậy $P(X)$ nằm trong $\mathcal{U}_{i+1}$. Cho $H(f)$ nói rằng $f$ liên tục: nghịch ảnh của một tập mở là mở. Ở đây $H_{\alpha\beta}(\mathrm{id})$ nói rằng mọi tập $\beta$-mở đều là $\alpha$-mở, và cả hai chiều cùng nhau cho $\alpha = \beta$ nhờ tính ngoại diên của mệnh đề và tính ngoại diên của hàm. Như với các tập sắp thứ tự bộ phận, điều này dùng các tiên đề đơn trị cho $\mathcal{U}_i$ và $\mathcal{U}_{i+1}$.
:::

Với các tập sắp thứ tự bộ phận và các không gian, điều kiện về $f^{-1}$ không tự động đúng. Trên tập hợp $\mathbf{2}$, ánh xạ đồng nhất là đơn điệu từ thứ tự rời rạc, chỉ có $0 \le 0$ và $1 \le 1$, tới thứ tự có $0 \le 1$. Nghịch đảo của nó không đơn điệu. Cũng vậy, một song ánh liên tục không nhất thiết là một phép đồng phôi. Vậy một đường giữa các tập sắp thứ tự bộ phận là một đẳng cấu thứ tự theo cả hai chiều, và một đường giữa các không gian là một phép đồng phôi, không phải là một song ánh liên tục.

## Hai phép đếm

Hệ quả biến việc phân loại các cấu trúc chỉ sai khác một đẳng cấu thành một phát biểu về các đường. Hai trường hợp nhỏ cho thấy điều đó.

::: example ex:sipr-magmas-two (Magma có hai phần tử)
Một magma trên $\mathbf{2}$ là một bảng có bốn ô với giá trị trong $\mathbf{2}$, nên có $2^4 = 16$ magma như vậy. Hai magma trong số đó đẳng cấu đúng khi phép đổi chỗ $\sigma$ mang magma này tới magma kia, nghĩa là khi $m'(\sigma x, \sigma y) = \sigma(m(x, y))$ với mọi $x, y$. Một bảng được $\sigma$ giữ cố định được xác định bởi hai ô $m(0, 0)$ và $m(0, 1)$ của nó, vì $m(1, 1) = \sigma(m(0, 0))$ và $m(1, 0) = \sigma(m(0, 1))$. Vậy có 4 bảng được giữ cố định, và 12 bảng còn lại chia thành từng cặp. Có $4 + 6 = 10$ lớp, như bổ đề Burnside cũng cho: $(16 + 4)/2 = 10$ (@thm:act-burnside). Theo @ex:sipr-more-structures, đây là 10 magma chỉ sai khác các đường. Mỗi bảng trong 4 bảng được giữ cố định có hai vòng, và mỗi lớp trong 6 lớp còn lại có một vòng. Vậy tổng của $1/|\mathrm{Aut}|$ trên các lớp là $4 \cdot \tfrac12 + 6 = 8 = 16/2$.
:::

::: example ex:sipr-order-four (Các nhóm cấp 4)
Cho $\mathrm{Group}_4 := \sum_{G : \mathrm{Group}_{\mathcal{U}_0}} \| X_G \simeq \mathrm{Fin}(4) \|$, trong đó $X_G$ là tập nền của $G$. Ta khẳng định:

1. với mỗi $G : \mathrm{Group}_4$, theo nghĩa tồn tại thuần túy, $G = \mathbb{Z}/4$ hoặc $G = V_4$;
2. $\mathbb{Z}/4 = V_4$ không có phần tử nào, kể cả theo nghĩa tồn tại thuần túy;
3. $(\mathbb{Z}/4 = \mathbb{Z}/4)$ có 2 phần tử và $(V_4 = V_4)$ có 6 phần tử.

Ở đây $\mathbb{Z}/4$ và $V_4$ chỉ các nhóm này trên $\mathrm{Fin}(4)$, với $|\mathrm{id}|$ làm thành phần thứ hai. Theo @prop:ntyp-subtype-paths, các đường trong $\mathrm{Group}_4$ là các đường trong $\mathrm{Group}_{\mathcal{U}_0}$. Chứng minh dùng tiên đề đơn trị cho $\mathcal{U}_0$.

Phần 1 là một mệnh đề, nên theo @cor:trnc-recursion, ta có thể giả sử có một tương đương $X_G \simeq \mathrm{Fin}(4)$. Khi đó đẳng thức trong $X_G$ là quyết định được, và ta có thể kiểm tra bốn phần tử. Theo @cor:cos-order-divides, mỗi phần tử có cấp 1, 2 hoặc 4. Nếu có một $g$ cấp 4 thì $e, g, g^2, g^3$ là bốn phần tử, và $g^k \mapsto k$ là một đẳng cấu $G \cong \mathbb{Z}/4$. Nếu không thì $x^2 = e$ với mọi $x$. Cho $a \ne b$ là hai phần tử khác $e$. Khi đó $ab \ne e$, vì $b \ne a^{-1} = a$, và $ab \ne a$, $ab \ne b$ theo luật giản ước. Vậy $ab$ là phần tử thứ tư $c$. Cũng vậy, $ba = c$, và cả bảng là bảng của $V_4$. Trong cả hai trường hợp, @cor:sipr-groups biến đẳng cấu thành một đường. Với phần 2, ta cần một ánh xạ $\| \mathbb{Z}/4 = V_4 \| \to \mathbf{0}$, và theo @cor:trnc-recursion, chỉ cần một ánh xạ trên các đường. Một đường sẽ cho một đẳng cấu, và đẳng cấu bảo toàn cấp của các phần tử (@prop:grp-isomorphism-invariants), nhưng $\mathbb{Z}/4$ có một phần tử cấp 4 còn $V_4$ thì không. Phần 3 suy ra từ mục các vòng trong danh sách sau @cor:sipr-groups: $\mathrm{Aut}(\mathbb{Z}/4)$ có 2 phần tử, và $\mathrm{Aut}(V_4)$ là một bản sao của $S_3$ (@ex:hom-automorphisms).
:::

Các *thành phần liên thông* của một kiểu $A$ là các phần tử của $\lVert A \rVert_0$, phép $0$-chặt cụt của nó (@def:trnc-n). Kiểu $\mathrm{Group}_4$ có hai thành phần liên thông, $\lvert \mathbb{Z}/4 \rvert_0$ và $\lvert V_4 \rvert_0$. Mỗi $z : \lVert \mathrm{Group}_4 \rVert_0$ bằng một trong hai thành phần đó theo nghĩa tồn tại thuần túy, bằng quy nạp theo $z$ với đích là họ các mệnh đề này và bằng phần 1 cùng với $\mathrm{ap}_{\lvert \cdot \rvert_0}$. Hai thành phần này khác nhau. Kiểu $\mathrm{hProp}_{\mathcal{U}_1}$ là một tập hợp theo @thm:ntyp-type-of-types, với tiên đề đơn trị cho $\mathcal{U}_1$. Vậy quy tắc quy nạp của @def:trnc-n cho một ánh xạ $c : \lVert \mathrm{Group}_4 \rVert_0 \to \mathrm{hProp}_{\mathcal{U}_1}$ với $c(\lvert G \rvert_0) \equiv \lVert G = \mathbb{Z}/4 \rVert$. Một đường $\lvert \mathbb{Z}/4 \rvert_0 = \lvert V_4 \rvert_0$ sẽ cho $c(\lvert \mathbb{Z}/4 \rvert_0) = c(\lvert V_4 \rvert_0)$, và phép vận chuyển sẽ mang $\lvert \mathrm{refl} \rvert$ tới một phần tử của $\lVert V_4 = \mathbb{Z}/4 \rVert$, trái với phần 2. Theo phần 3, kiểu $\mathrm{Group}_4$ không phải là một tập hợp. Nó là một 1-kiểu, theo @prop:sipr-objects-level và @prop:ntyp-subtype-paths. @fig:sipr-order-four vẽ kết quả này.

::: figure fig:sipr-order-four {fig=f11-sipr-order-four width=0.8}
Kiểu các nhóm cấp 4 như một 1-kiểu. Nó có hai thành phần liên thông, một quanh $\mathbb{Z}/4$ và một quanh $V_4$. Mỗi vòng vẽ tại một điểm là một đường khác $\mathrm{refl}$ từ nhóm tới chính nó: một vòng tại $\mathbb{Z}/4$ và năm vòng tại $V_4$.
:::

Phép đếm các bảng nhóm trên một tập hợp cố định cũng suy ra từ các số này. Nhóm $S_4$ các hoán vị của $\mathrm{Fin}(4)$ tác động lên tập hợp các cấu trúc nhóm trên $\mathrm{Fin}(4)$ bằng cách đổi các tên. Nhóm con ổn định của một bảng là nhóm các tự đẳng cấu của nó. Theo định lý quỹ đạo-nhóm con ổn định (@thm:act-orbit-stabilizer), có $24/2 = 12$ bảng cyclic và $24/6 = 4$ bảng Klein, tổng cộng 16 bảng. Gói Go `examples/F11/structures` liệt kê cả 16 bảng và chia chúng thành hai lớp. Một mô hình hữu hạn kiểu này minh họa ví dụ; nó không chứng minh định lý nào. Với một tương đương $X_G \simeq \mathrm{Fin}(4)$ được cho sẵn thay cho một tương đương theo nghĩa tồn tại thuần túy, kiểu này trở thành tập hợp của 16 bảng đó (@exr:sipr-given-equivalence).

::: check chk:sipr-algebra

1. Trong Bước 2 của chứng minh @cor:sipr-groups, chiều nào của điều kiện chuẩn đã được dùng?
2. Hãy cho một họ $Q$ trên $\mathrm{Group}_{\mathcal{U}_0}$ với $Q(\mathbb{Z}/4)$ có phần tử và $Q(V_4)$ rỗng.
3. Trên $\mathbf{2}$, những thứ tự nào trong ba thứ tự bộ phận là đẳng cấu với nhau, và mỗi thứ tự có bao nhiêu vòng trong kiểu các tập sắp thứ tự bộ phận?
:::
