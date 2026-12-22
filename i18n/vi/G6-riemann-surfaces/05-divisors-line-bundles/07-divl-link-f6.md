---
title: "Liên kết: ước và bó"
source: content/G6-riemann-surfaces/05-divisors-line-bundles/07-divl-link-f6.md
source_hash: "60d62229"
translator: agent
reviewed_by: ""
---

F6 đã dựng các bó, thớ và dãy khớp. Mục này phát biểu lại $L(D)$ bằng ngôn ngữ đó. Các chương sau không phụ thuộc vào mục này.

## Bó của một ước {#sec:divl-link-sheaf link=F6}

Cho $D$ là một ước trên mặt compact $X$. Với một tập mở $U \subseteq X$, gọi $\mathcal{O}(D)(U)$ là không gian vectơ các hàm phân hình $f$ trên $U$ với $\operatorname{ord}_p f \geq - D(p)$ với mỗi $p \in U$. Ở đây hàm bằng $0$ gần $p$ được coi là có cấp $\infty$ tại đó. Điều kiện này mang tính địa phương, nên các không gian này cùng các ánh xạ thu hẹp lập thành một bó (@def:shv-sheaf). Theo @thm:divl-bundle-divisor, đó là bó các lát cắt chỉnh hình của phân thớ đường $O(D)$. Với $D = 0$, nó là bó $\mathcal{O}$ các hàm chỉnh hình. Các lát cắt của nó trên toàn $X$ là $L(D)$.

Nếu $D \leq E$ thì $\mathcal{O}(D)$ là một bó con của $\mathcal{O}(E)$. Với $E = D + p$, ánh xạ $c$ trong chứng minh của @thm:divl-dimension-bound gửi một hàm tới hệ số của nó tại $z^{-D(p) - 1}$. Nó cho một dãy khớp các bó
$$ 0 \to \mathcal{O}(D) \to \mathcal{O}(D + p) \to S_p \to 0 , $$ {#eq:divl-sheaf-sequence}
trong đó $S_p$ là bó chọc trời với nhóm $\mathbb{C}$ tại $p$ (@def:shv-skyscraper). Dãy khớp tại $S_p$, vì gần $p$ hàm $z^{-D(p) - 1}$ có hệ số $1$. Trên các lát cắt trên $X$, ánh xạ cuối không nhất thiết là toàn ánh. Trên một xuyến với $D = 0$, ta có $L([0]) = L(0)$, nên không có hàm toàn cục nào có hệ số $1$. Điều tương tự xảy ra trong @prop:shv-exponential: một hàm liên tục không có không điểm trên $\mathbb{C} \setminus \{ 0 \}$ có một lôgarit liên tục gần mỗi điểm, nhưng không phải lúc nào cũng có một lôgarit toàn cục. Phần còn thiếu được đo bởi một nhóm đối đồng điều. Trong Chương 6, không gian $H^1(D)$ đóng vai trò này, và nó được dựng mà không cần bó.

Các hàm chuyển của một phân thớ đường là các lát cắt trên các tập $U_i \cap U_j$ của bó $\mathcal{O}^*$ các hàm chỉnh hình không có không điểm. Các đẳng thức @eq:divl-cocycle và @eq:divl-isomorphic cho biết những họ nào được coi là như nhau. Theo ngôn ngữ đối đồng điều bó, các phân thớ đường sai khác đẳng cấu chính là các phần tử của nhóm đối đồng điều thứ nhất của $\mathcal{O}^*$.
