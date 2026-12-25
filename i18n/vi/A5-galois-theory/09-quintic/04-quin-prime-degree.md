---
title: Bậc nguyên tố với hai nghiệm không thực
source: content/A5-galois-theory/09-quintic/04-quin-prime-degree.md
source_hash: "59ca47e6"
translator: agent
reviewed_by: ""
---

Chứng minh cho $x^5 - 4x + 2$ dùng ba sự kiện: bậc là một số nguyên tố, đa thức bất khả quy, và đúng hai nghiệm không thực. Không có điều gì khác về đa thức này tham gia. Mục này phát biểu định lý tổng quát và dựng một đa thức như vậy ở mọi bậc nguyên tố.

## Định lý

::: theorem thm:quin-prime-two-nonreal (Bậc nguyên tố với đúng hai nghiệm không thực)
Cho $p$ là một số nguyên tố và $f \in \mathbb{Q}[x]$ bất khả quy bậc $p$, với đúng hai nghiệm không thực trong $\mathbb{C}$. Khi đó nhóm Galois của $f$ trên $\mathbb{Q}$ là $S_p$. Nếu $p \ge 5$, thì $f$ không giải được bằng căn thức.
:::

::: proof
Cho $G$ là nhóm Galois, tác động lên $p$ nghiệm. Vì $f$ bất khả quy, $p$ chia hết $\lvert G\rvert$ (@prop:ftgt-transitive), nên $G$ có một phần tử cấp $p$ (@thm:act-cauchy). Trong $S_p$, một phần tử cấp $p$ là một $p$-chu trình, vì bội chung nhỏ nhất của các độ dài chu trình của nó là $p$ và không chu trình nào dài hơn $p$. Phép liên hợp phức hạn chế thành một chuyển vị trong $G$ (@prop:quin-conjugation). Theo @prop:quin-cycle-transposition, $G = S_p$. Với $p \ge 5$, nhóm $S_p$ không giải được (@thm:solv-sn), và tiêu chuẩn Galois (@thm:kumm-criterion) hoàn tất chứng minh.
:::

::: lean thm:quin-prime-two-nonreal
:::

Giả thiết về các nghiệm không thể làm yếu thành “có một số nghiệm không thực”. Với bốn nghiệm không thực, phép liên hợp là tích của hai chuyển vị, và nhóm sinh ra cùng với một 5-chu trình có thể là $D_5$, như với $x^5 - 5x + 12$ (@sec:quin-solvable). Bậc cũng phải là số nguyên tố. Ở bậc 4, một 4-chu trình và một chuyển vị có thể sinh ra một nhóm cấp 8.

## Một đa thức ở mỗi bậc nguyên tố

Với mọi số nguyên tố $p \ge 5$, có một đa thức bất khả quy bậc $p$ với đúng $p - 2$ nghiệm thực. Phép dựng bắt đầu từ một đa thức có các nghiệm thực được biết chính xác rồi dịch nó xuống một chút.

::: proposition prop:quin-build-prime (Các đa thức có nhóm $S_p$) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $p \ge 5$ là số nguyên tố và $m = (p - 3)/2$. Đặt
$$
g(x) = (x^2 + 2)\, x\, (x^2 - 2^2)(x^2 - 4^2) \cdots (x^2 - (2m)^2),
$$
một đa thức bậc $2 + 1 + 2m = p$ có hệ số nguyên. Với mọi số nguyên lẻ $N$ đủ lớn, đa thức $f = N g - 2$ bất khả quy trên $\mathbb{Q}$ và có đúng hai nghiệm không thực. Vậy nhóm Galois của nó là $S_p$.
:::

::: proof
Các nghiệm thực của $g$ là $p - 2$ số nguyên chẵn $0, \pm 2, \dots, \pm 2m$, và $g$ đổi dấu tại mỗi số đó. Tại các số nguyên lẻ nằm giữa chúng, $g$ là một số nguyên khác 0, nên tại đó $\lvert g(k)\rvert \ge 1$. Với $N \ge 3$, giá trị $N g(k) - 2$ có dấu của $g(k)$ tại mỗi số lẻ $k$ với $\lvert k\rvert \le 2m + 1$. Giữa hai số nguyên lẻ liên tiếp $k < k + 2$ trong phạm vi đó, $g$ có đúng một nghiệm đơn, nên $g(k)$ và $g(k + 2)$ trái dấu. Các số nguyên lẻ từ $-(2m + 1)$ đến $2m + 1$ cắt ra $2m + 1 = p - 2$ khoảng như vậy, và $f$ đổi dấu trên mỗi khoảng. Vậy $f$ có ít nhất $p - 2$ nghiệm thực, mỗi khoảng một nghiệm.

Tiếp theo, $f$ có nhiều nhất $p - 2$ nghiệm thực. Viết $\alpha_1, \dots, \alpha_p$ cho các nghiệm của $f$ trong $\mathbb{C}$. Các nghiệm của $g$ là $\beta_j = 0, \pm 2, \dots, \pm 2m$ và $\pm i\sqrt 2$. Vì $f = N g - 2$ có cùng hệ số cao nhất $N$ và cùng các hệ số ở bậc $p - 1$ và $p - 2$ với $Ng$, hai tổng lũy thừa đầu tiên bằng nhau:
$$
\sum_k \alpha_k = \sum_j \beta_j = 0, \qquad \sum_k \alpha_k^2 = \sum_j \beta_j^2 = 2\sum_{n=1}^{m} (2n)^2 - 4.
$$
Ở đây ta dùng $p - 2 \ge 1$: hệ số tự do $-2$ nằm ở bậc 0, thấp hơn bậc $p - 2$. Khi $N \to \infty$, các nghiệm của $f$ tiến tới các nghiệm của $g$, vì $f/N \to g$ theo từng hệ số. Vậy với $N$ lớn, $p - 2$ nghiệm thực tìm được ở trên nằm trong một khoảng cách nhỏ $\eta$ từ các số nguyên chẵn. Khi đó tổng bình phương của chúng ít nhất là $2\sum (2n)^2 - \varepsilon$, trong đó $\varepsilon$ nhỏ cùng với $\eta$. Nếu cả $p$ nghiệm đều thực, thì hai nghiệm còn lại có tổng bình phương nhiều nhất là $-4 + \varepsilon < 0$. Điều đó không thể xảy ra với các số thực. Vậy đúng hai nghiệm không thực.

Cuối cùng, $f = N g - 2$ là đa thức Eisenstein tại 2 khi $N$ lẻ. Mọi hệ số của $g$ dưới hệ số cao nhất đều chẵn, vì mỗi nhân tử $x^2 - (2n)^2$ và $x^2 + 2$ có các hệ số bậc thấp chẵn. Hệ số cao nhất $N$ lẻ, và hệ số tự do $N g(0) - 2 = -2$ không chia hết cho 4. Vậy $f$ bất khả quy (@thm:irrt-eisenstein), và @thm:quin-prime-two-nonreal cho nhóm.
:::

Với các số nguyên tố nhỏ, $N = 1$ đã đủ, và điều này được kiểm tra bằng phép đếm Sturm của @alg:quin-sturm. Với $p = 5$, $g = (x^2 + 2)\,x\,(x^2 - 4)$ và
$$
f = x^5 - 2x^3 - 8x - 2,
$$
với các nghiệm thực gần $-1.9556$, $-0.2464$ và $2.0394$. Với $p = 7$,
$$
f = x^7 - 18x^5 + 24x^3 + 128x - 2,
$$
với năm nghiệm thực gần $-4.0$, $-2.0$, $0.016$, $2.0$ và $4.0$, và cặp không thực $-0.0046 \pm 1.4142\,i$ (@fig:quin-prime-degree). Với $p = 11$, đa thức $x^{11} - 118x^9 + 4128x^7 - 43744x^5 + 42496x^3 + 294912x - 2$ có chín nghiệm thực. Cả ba đa thức đều là đa thức Eisenstein tại 2, nên mỗi đa thức có nhóm đối xứng đầy đủ.

::: figure fig:quin-prime-degree {fig=a5-quin-prime-degree width=0.95}
Đa thức bậc bảy $x^7 - 18x^5 + 24x^3 + 128x - 2$. Trái: đồ thị, thu nhỏ 1000 lần, cắt trục gần $-4, -2, 0, 2, 4$; các điểm rỗng đánh dấu các số nguyên chẵn, là nghiệm của $g$. Phải: bảy nghiệm trong mặt phẳng. Năm nghiệm nằm trên trục thực, và cặp gần $\pm i\sqrt 2$ đến từ nhân tử $x^2 + 2$. Phép liên hợp đổi chỗ cặp đó, một chuyển vị.
:::

Vậy định lý Abel-Ruffini có các ví dụ tường minh ở mọi bậc nguyên tố $p \ge 5$. Một đa thức bậc $n$ có nhóm $S_n$ tồn tại với mọi $n$, nguyên tố hay không. Chứng minh dùng định lý bất khả quy Hilbert (@prop:cgal-hilbert-irreducibility).

::: check chk:quin-prime-degree
1. Viết ra $g$ và $f = g - 2$ với $p = 5$ trong phép dựng ở trên. $f$ có phải là đa thức Eisenstein tại 2 không?
2. Vì sao chứng minh của @thm:quin-prime-two-nonreal thất bại với một đa thức bậc bốn bất khả quy có hai nghiệm không thực?
3. Một đa thức bậc năm bất khả quy trên $\mathbb{Q}$ có năm nghiệm thực. Lập luận này có quyết định được nhóm của nó không?
:::
