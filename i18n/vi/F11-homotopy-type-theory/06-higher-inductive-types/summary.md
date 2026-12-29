---
title: "Tóm tắt"
source: content/F11-homotopy-type-theory/06-higher-inductive-types/summary.md
source_hash: "adeb5ed8"
translator: agent
reviewed_by: ""
---

- Một kiểu quy nạp bậc cao có các hàm tạo điểm và các hàm tạo đường. Quy tắc quy nạp của nó tính trên các điểm theo phán đoán, và tính trên các đường chỉ nhờ một đường có tên (@def:hits-circle, @pit:hits-loop-rule).
- Một ánh xạ đi ra từ đường tròn là một điểm với một vòng, và một lát cắt là một điểm với một vòng nằm trên $\mathrm{loop}$ (@thm:hits-circle-universal). Vòng $\mathrm{loop}$ không phải là $\mathrm{refl}$, vì đường tròn tác động lên $\mathbf{2}$ bằng phép đổi chỗ (@prop:hits-loop-nontrivial, @ex:hits-circle-swap).
- Đối tích thớ đồng luân của một span dán hai kiểu dọc theo một kiểu thứ ba (@def:hits-pushout). Một ánh xạ đi ra từ nó là một đối nón (@thm:hits-pushout-universal), và các đường giữa các đối nón là các hình vuông (@prop:hits-cocone-paths). Nhờ tính đơn trị, các span tương đương có các đối tích thớ tương đương (@prop:hits-pushout-equivalence).
- Bộ đối cân bằng của hai ánh xạ là một đối tích thớ, và một ánh xạ đi ra từ nó là một ánh xạ cùng với một đường giữa hai hợp thành (@def:hits-coequalizer, @prop:hits-coequalizer-universal). Một lát cắt trên $A$ với các đường nằm trên $\kappa$ cho một lát cắt trên bộ đối cân bằng (@cor:hits-coequalizer-induction).
- Phép treo, phép nối hai kiểu, tổng nêm và đối thớ là các đối tích thớ (@def:hits-suspension, @def:hits-join-wedge-cofiber). Đường tròn là phép treo của $\mathbf{2}$, và phép nối với $\mathbf{2}$ là phép treo (@thm:hits-circle-suspension, @prop:hits-join-two).
- Các mặt cầu là $S^0 := \mathbf{2}$, đường tròn $S^1$, và $S^{n+1} := \Sigma S^n$ với $n \ge 1$ (@def:hits-spheres). Các ánh xạ bảo toàn điểm gốc đi ra từ $\Sigma A$ là các ánh xạ bảo toàn điểm gốc đi vào một không gian vòng, và các ánh xạ bảo toàn điểm gốc đi ra từ $S^n$ là các phần tử của $\Omega^n$ (@thm:hits-suspension-loops).
- Hai kiểu có các ánh xạ đi ra tương đương một cách tự nhiên thì tương đương với nhau (@lem:hits-yoneda). Một kiểu dữ liệu với một hàm $D(h)$ là đủ cho phép so sánh (@cor:hits-yoneda-data).
- Không gian toàn phần của một họ trên một đối tích thớ là đối tích thớ của span toàn phần (@thm:hits-flattening). Trên một bộ đối cân bằng, nó lại là một bộ đối cân bằng, và trên đường tròn, nó là một bộ đối cân bằng (@cor:hits-flattening-coequalizer, @cor:hits-flattening-circle).
- Một phép treo đưa được ra ngoài một phép nối, và phép nối của hai đường tròn là $S^3$ (@prop:hits-join-suspension, @cor:hits-join-circles). Bằng quy nạp, $S^n * S^m \simeq S^{n+m+1}$ với mọi $n, m \ge 0$ (@cor:hits-join-of-spheres). Chứng minh so sánh các ánh xạ đi ra, và để lại các đường giữa các đường cho quy nạp đường (@lem:hits-glue-square).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S^1$, $\mathrm{base}$, $\mathrm{loop}$ | kiểu đường tròn, với hàm tạo điểm $\mathrm{base}$ và hàm tạo đường $\mathrm{loop}$ | @sec:hits-circle |
| $\mathrm{ind}_{S^1}(b, \ell)$ | lát cắt của một họ trên đường tròn, với giá trị $b$ tại $\mathrm{base}$ và đường $\ell$ nằm trên $\mathrm{loop}$ | @sec:hits-circle |
| $\beta_{S^1}(b, \ell)$ | đường cho quy tắc tính của phép quy nạp trên đường tròn tại $\mathrm{loop}$ | @sec:hits-circle |
| $\mathrm{rec}_{S^1}(a, p)$ | ánh xạ đi ra từ đường tròn, đưa $\mathrm{base}$ tới $a$ và $\mathrm{loop}$ tới $p$ | @sec:hits-circle |
| $B \sqcup^A C$ | đối tích thớ đồng luân của một span $B \leftarrow A \rightarrow C$ gồm các kiểu | @sec:hits-pushouts |
| $\mathrm{glue}(a)$ | hàm tạo đường của một đối tích thớ, từ $\mathrm{inl}(f(a))$ tới $\mathrm{inr}(g(a))$ | @sec:hits-pushouts |
| $\mathrm{cocone}(Y)$ | kiểu của các đối nón dưới một span với đỉnh $Y$ | @sec:hits-pushouts |
| $\mathrm{rec}_{\sqcup}(h, k, G)$ | ánh xạ đi ra từ một đối tích thớ, được cho bởi đối nón $(h, k, G)$ | @sec:hits-pushouts |
| $\mathrm{coeq}(f, g)$ | bộ đối cân bằng của hai ánh xạ $f, g : E \to A$ | @sec:hits-pushouts |
| $\Sigma A$ | phép treo của kiểu $A$ | @sec:hits-suspensions |
| $\mathrm{N}$, $\mathrm{S}$ | cực bắc và cực nam của một phép treo | @sec:hits-suspensions |
| $\mathrm{merid}(a)$ | kinh tuyến qua $a$ của một phép treo, một đường từ $\mathrm{N}$ tới $\mathrm{S}$ | @sec:hits-suspensions |
| $S^n$ | kiểu mặt cầu $n$ chiều | @sec:hits-suspensions |
| $\sigma(a)$ | vòng $\mathrm{merid}(a) \bullet \mathrm{merid}(a_0)^{-1}$ tại cực bắc | @sec:hits-suspensions |
| $X \to_\bullet Y$ | kiểu của các ánh xạ bảo toàn điểm gốc từ $X$ tới $Y$ | @sec:hits-suspensions |
| $A * B$ | phép nối của hai kiểu $A$ và $B$ | @sec:hits-joins |
| $A \vee B$ | tổng nêm của hai kiểu có điểm gốc | @sec:hits-joins |
| $C_f$ | đối thớ của ánh xạ $f$ giữa các kiểu | @sec:hits-joins |
| $\tau_a(u)$ | đường từ kết quả vận chuyển $u$ dọc theo $\mathrm{glue}(a)$ tới $e_a(u)$ | @sec:hits-flattening |
| $P_{(X, e)}$ | họ trên đường tròn với thớ $X$ và phép vận chuyển $e$ dọc theo $\mathrm{loop}$ | @sec:hits-flattening |
| $\mathrm{conv}_p$ | tương đương từ các đường nằm trên $p$ trong một họ đường tới một đường trong đáy | @sec:hits-join-spheres |
| $\omega(\gamma, p)$ | đường từ $\mathrm{ap}_j(p)$ tới $\gamma(x) \bullet \gamma(x')^{-1}$ với một họ đường $\gamma$ | @sec:hits-join-spheres |
