---
title: "Các dạng phân rã"
source: content/T2-algebraic-number-theory/04-ramification/09-ramk-shapes.md
source_hash: "4b811b68"
translator: agent
reviewed_by: ""
---

Ta trở lại với thí nghiệm thứ hai của @sec:ramk-opening. Câu hỏi là những số nguyên tố $p \equiv 1 \pmod 3$ nào có ba nghiệm của $x^3 \equiv 2$. Bây giờ ta có thể nói mỗi dạng xuất hiện thường xuyên đến mức nào, và vì sao không phương trình đồng dư nào quyết định điều đó.

## Một cách đếm

Biệt thức của $x^3 - 2$ là $-108$, nên mọi số nguyên tố khác $2$ và $3$ không phân nhánh trong $L = \mathbb{Q}(\sqrt[3]{2}, \omega)$, và lớp Frobenius của nó là một trong ba lớp của $S_3$. Theo @prop:ramk-cycles, lớp này xác định dạng phân rã trong $K = \mathbb{Q}(\sqrt[3]{2})$. Có $1227$ số nguyên tố như thế nhỏ hơn $10000$, và @alg:ramk-frobenius đếm chúng.

| dạng trong $K$ | lớp Frobenius | số nguyên tố nhỏ hơn 10000 | tỉ lệ | cỡ của lớp chia cho 6 |
| --- | --- | --- | --- | --- |
| phân rã hoàn toàn | phần tử đơn vị | 200 | 0.1630 | 0.1667 |
| các chuẩn $p$ và $p^2$ | 3 chuyển vị | 616 | 0.5020 | 0.5000 |
| trơ | 2 chu trình độ dài 3 | 411 | 0.3350 | 0.3333 |

Các tỉ lệ gần với $\frac16$, $\frac12$ và $\frac13$ (@fig:ramk-shapes). Định lý Chebotarev, mà A5 phát biểu trong @thm:cgal-chebotarev, nói rằng đây là các giới hạn. Mọi phần tử của nhóm là phần tử Frobenius thường xuyên như nhau. Trong tập này định lý được phát biểu mà không chứng minh. Tỉ lệ $\frac12$ cần ít hơn thế. Nó là tỉ lệ của các số nguyên tố $p \equiv 2 \pmod 3$, và đây là một nửa của mọi số nguyên tố theo dạng mạnh của định lý Dirichlet.

::: figure fig:ramk-shapes {fig=t2-ramk-shapes width=0.9}
Tỉ lệ của ba dạng phân rã trong $\mathbb{Q}(\sqrt[3]{2})$ trong các số nguyên tố từ $5$ đến $X$, với $X$ tới $10000$. Các đường đứt nét là $\frac12$, $\frac13$ và $\frac16$. Bên phải là phân tích của $p$ cho mỗi đường cong, trong đó $\mathfrak{p}$ và $\mathfrak{q}$ có chuẩn $p$ và $p^2$.
:::

## Không phương trình đồng dư nào quyết định

Với một trường bậc hai, dạng phân rã của $p$ chỉ phụ thuộc vào $p$ modulo $\lvert d_K \rvert$, như Chương 8 chứng minh. Với $K = \mathbb{Q}(\sqrt[3]{2})$ không có số nào như thế.

::: proposition prop:ramk-no-congruence (Phân rã hoàn toàn không phải là một điều kiện đồng dư trong một trường không abel) {lean="none: chứng minh dùng định lý mật độ Chebotarev, mà Mathlib không có"}
Cho $K$ là một trường số, cho $L$ là bao đóng Galois của nó trên $\mathbb{Q}$, và giả sử $\operatorname{Gal}(L/\mathbb{Q})$ không abel. Khi đó với mọi $m \geq 1$ có vô hạn số nguyên tố $p \equiv 1 \pmod m$ phân rã hoàn toàn trong $K$, và vô hạn số nguyên tố $p \equiv 1 \pmod m$ không phân rã hoàn toàn ở đó.
:::

::: proof
Ta dùng định lý Chebotarev. Cho $M = L(\zeta_m)$, một mở rộng Galois của $\mathbb{Q}$. Một số nguyên tố không phân nhánh trong $M$ và có phần tử Frobenius $1$ ở đó thì phân rã hoàn toàn trong $M$. Vậy nó phân rã hoàn toàn trong $K$ và trong $\mathbb{Q}(\zeta_m)$, và nó là $1$ modulo $m$ theo @thm:ramk-cyclotomic. Có vô hạn số nguyên tố như vậy. Ở đây và dưới đây ta bỏ qua hữu hạn số nguyên tố chia hết $m$.

Trường $L$ không nằm trong $\mathbb{Q}(\zeta_m)$, vì nếu không thì $\operatorname{Gal}(L/\mathbb{Q})$ là một thương của một nhóm abel. Vậy $M \neq \mathbb{Q}(\zeta_m)$, và có $\sigma \neq 1$ trong $\operatorname{Gal}(M/\mathbb{Q}(\zeta_m))$. Vô hạn số nguyên tố $p$ có $\sigma$ trong lớp Frobenius của chúng. Lớp của $\sigma$ nằm trong nhóm con chuẩn tắc $\operatorname{Gal}(M/\mathbb{Q}(\zeta_m))$, nên $p \equiv 1 \pmod m$. Vì $\sigma \neq 1$ và $M = L(\zeta_m)$, thu hẹp của $\sigma$ lên $L$ khác $1$. Vậy $p$ không phân rã hoàn toàn trong $L$, và theo @prop:ramk-split-subfield nó không phân rã hoàn toàn trong $K$.
:::

Vậy cặp $19$ và $109$ của Mục 1 có vô hạn cặp giống như nó với mỗi modulo. Phát biểu đầy đủ là: các số nguyên tố phân rã hoàn toàn trong $K$ được cho bởi các phương trình đồng dư khi và chỉ khi bao đóng Galois của $K$ là abel trên $\mathbb{Q}$. Bài báo [@wyman1972] giải thích điều này với nhiều ví dụ. Một chiều là @prop:ramk-no-congruence. Chiều kia dùng định lý Kronecker-Weber (A5, @thm:cycl-kronecker-weber), định lý đặt mọi trường abel vào một $\mathbb{Q}(\zeta_m)$ nào đó.

Có một quy tắc cho $\sqrt[3]{2}$, nhưng nó thuộc một kiểu khác. Chẳng hạn, $x^3 \equiv 2 \pmod p$ có ba nghiệm với một số nguyên tố $p \equiv 1 \pmod 3$ khi và chỉ khi $p = a^2 + 27b^2$ với các số nguyên $a$ và $b$ [@cox2013]. Vậy $31 = 4 + 27$ và $43 = 16 + 27$ có ba nghiệm. Trong lý thuyết trường các lớp, điều này lại trở thành một điều kiện đồng dư, cho các iđêan của $\mathbb{Q}(\omega)$ thay cho các số nguyên.

::: check chk:ramk-shapes
1. Về lâu dài, một số nguyên tố phân rã hoàn toàn thường xuyên đến mức nào trong một trường $K$ bậc $n$ mà bao đóng Galois của nó có nhóm $S_n$?
2. Trường của một nghiệm của $x^3 - 3x + 1$ là Galois trên $\mathbb{Q}$ và có $d_K = 81$. Những dạng nào xuất hiện với các số nguyên tố không phân nhánh, và với tỉ lệ nào?
3. Viết $109$ và $127$ dưới dạng $a^2 + 27b^2$.
:::
