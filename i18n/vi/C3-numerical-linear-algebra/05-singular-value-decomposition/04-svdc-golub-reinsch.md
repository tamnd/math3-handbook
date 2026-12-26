---
title: Thuật toán Golub-Reinsch
source: content/C3-numerical-linear-algebra/05-singular-value-decomposition/04-svdc-golub-reinsch.md
source_hash: "e9ee6f03"
translator: agent
reviewed_by: ""
---

Sau @alg:svdc-bidiagonalize, các giá trị kỳ dị của $A$ là các giá trị kỳ dị của ma trận hai đường chéo $B$. Golub và Reinsch tìm chúng bằng thuật toán QR có dịch trên $T = B^{\mathsf T} B$, thực hiện ngay trên $B$ [@golub1970]. Với các cải tiến của mục này, phương pháp của họ là nhánh QR của SVD cho ma trận đặc trong LAPACK.

## Bước ẩn

Một bước QR trên $T$ với phép dịch $\mu$ phân tích $T - \mu I = Q R$ và thay $T$ bởi $R Q + \mu I = Q^{\mathsf T} T Q$. Bước Golub-Reinsch không bao giờ lập ra $T$. Nó áp dụng các phép quay vào $B$ từ hai phía và giữ $B$ ở dạng hai đường chéo, chỉ trừ một phần tử thừa, gọi là bướu. Phép quay đầu tiên $G_1$ tác động lên các cột 1 và 2. Đó là phép quay mà bước QR trên $T$ sẽ dùng đầu tiên, nên nó được chọn từ cột đầu của $T - \mu I$, tức là $(d_1^{2} - \mu, \; d_1 f_1, \; 0, \dots, 0)^{\mathsf T}$. Nó tạo ra bướu $b_{21}$. Một phép quay các hàng 1 và 2 khử bướu này và tạo ra $b_{13}$. Một phép quay các cột 2 và 3 khử bướu đó và tạo ra $b_{32}$, và cứ thế, cho tới khi bướu ra khỏi ma trận ở đáy (@fig:svdc-bulge).

::: figure fig:svdc-bulge {fig=c3-svdc-bulge width=0.95}
Một bước ẩn trên ma trận cỡ $5 \times 5$ với $d = (5, 4, 3, 2, 1)$ và mọi $f_i = 1$. Mỗi khung cho thấy ma trận sau một phép quay, của hai cột hoặc của hai hàng. Đường chéo chính và đường chéo trên có màu xám, còn bướu là ô màu nhấn đánh dấu $+$. Sau tám phép quay, $B$ lại là ma trận hai đường chéo, và $f_4$ đã giảm từ 1 xuống 0.089.
:::

::: proposition prop:svdc-implicit-shift (Bước ẩn là một bước QR) {lean="none: the proof rests on the implicit Q theorem, thm:qra-implicit-q, which is also not stated, and on the uniqueness of the QR factorization, which Mathlib does not have"}
Cho $B$ là một ma trận hai đường chéo trên cấp $n$ với mọi $d_i$ và $f_i$ khác không, cho $T = B^{\mathsf T} B$, và cho $\mu$ không phải là trị riêng của $T$. Cho $T - \mu I = Q R$ là một phân tích QR. Cho $\bar B = \bar U^{\mathsf T} B \bar V$ là ma trận hai đường chéo trên, với $\bar U$ và $\bar V$ trực giao và $\bar V e_1 = \pm Q e_1$. Khi đó
$$ \bar B^{\mathsf T} \bar B = D Q^{\mathsf T} T Q D $$ {#eq:svdc-implicit}
với một ma trận đường chéo $D$ có các phần tử $\pm 1$.
:::

Chứng minh là @exr:svdc-implicit-shift. Cả hai vế đều là ma trận ba đường chéo, đồng dạng trực giao với $T$ và được sinh ra từ cùng một vectơ đầu tiên, nên hệ thức truy hồi Lanczos của Chương 10 (@eq:arn-lanczos) buộc chúng trùng nhau. Các phép quay sau $G_1$ tác động lên các cột $2, \dots, n$, nên $\bar V e_1 = G_1 e_1$, và theo cách chọn $G_1$ thì vectơ này bằng $\pm Q e_1$.

## Phép dịch, phép hạ bậc và toàn bộ thuật toán

Phép dịch là [[wilkinson-shift|phép dịch Wilkinson]] của $T$ (@def:evc-wilkinson-shift): trị riêng của khối $2 \times 2$ cuối của $T$ gần với phần tử đường chéo cuối $t_{nn}$ của nó hơn. Khối này chỉ dính tới $d_{n - 1}$, $d_n$, $f_{n - 2}$ và $f_{n - 1}$. Như trong thuật toán QR đối xứng, $f_{n - 1}$ khi đó tiến về 0 rất nhanh, và ta hạ bậc. Một phần tử đường chéo trên thỏa
$$ \lvert f_i \rvert \le \varepsilon_{\mathrm{mach}} \bigl( \lvert d_i \rvert + \lvert d_{i + 1} \rvert \bigr) $$ {#eq:svdc-deflate}
được đặt bằng 0, và điều này tách $B$ thành hai khối. Ở đây $\varepsilon_{\mathrm{mach}} = 2^{-52} = 2u$ là epsilon máy. Phép thử này tương đối so với các phần tử lân cận, không so với $\lVert B \rVert_2$. Nó giữ mọi giá trị kỳ dị với độ chính xác tuyệt đối khoảng $\varepsilon_{\mathrm{mach}} \lVert B \rVert_2$. Demmel và Kahan đưa ra một phép thử chặt hơn, giữ được cả các giá trị nhỏ với độ chính xác tương đối cao [@demmel1990]. Mỗi bước làm việc trên khối không suy giảm được cuối cùng.

Một phần tử đường chéo bằng không cần được xử lý cẩn thận, vì bước có dịch giả thiết $B$ không suy giảm được và $T$ không suy biến. Nếu $d_i = 0$, các phép quay các hàng $i$ và $j$ với $j = i + 1, i + 2, \dots$ đẩy $f_i$ sang phải và ra khỏi khối. Nếu $i$ là chỉ số cuối của khối, thì thay vào đó các phép quay cột đẩy $f_{i - 1}$ lên trên và ra ngoài. Hàng $i$ hoặc cột $i$ trở thành bằng không, và khối tách ra với một giá trị kỳ dị bằng không.

::: algorithm alg:svdc-golub-reinsch (Thuật toán Golub-Reinsch)
1. lặp lại nhiều nhất $30n$ lần, sau đó dừng và báo lỗi:
2. | đặt $f_i \leftarrow 0$ với mọi $i$ thỏa @eq:svdc-deflate
3. | tìm khối không suy giảm được cuối cùng $lo, \dots, hi$; nếu không có, trả về các $\lvert d_i \rvert$
4. | nếu có $\lvert d_i \rvert \le \varepsilon_{\mathrm{mach}} \lVert B \rVert$ trong khối: đặt $d_i \leftarrow 0$, quay $f_i$ ra ngoài (hoặc $f_{i - 1}$ nếu $i = hi$), và quay về dòng 2
5. | $\mu \leftarrow$ phép dịch Wilkinson của khối
6. | nếu $\mu \le \varepsilon_{\mathrm{mach}} d_{lo}^{2}$: một bước không dịch trên khối, và quay về dòng 2
7. | $(y, z) \leftarrow (d_{lo}^{2} - \mu, \; d_{lo} f_{lo})$
8. | với $k = lo, \dots, hi - 1$:
9. | | quay các cột $k$, $k + 1$ của $B$ và $V$ sao cho $(y, z)$ trở thành $(r, 0)$
10. | | quay các hàng $k$, $k + 1$ của $B$, và các cột của $U$, sao cho $b_{k + 1, k}$ trở thành 0
11. | | nếu $k < hi - 1$: $(y, z) \leftarrow (b_{k, k + 1}, \; b_{k, k + 2})$
:::

Mỗi bước tốn $O(n)$ flop trên $B$, và $6m$ hoặc $6n$ flop cho mỗi phép quay áp dụng vào $U$ hoặc $V$. @fig:svdc-convergence cho thấy `GolubReinsch` trên một ma trận cỡ $10 \times 8$: 16 bước tìm ra 8 giá trị kỳ dị. Trên khối đầu tiên, $\lvert f_7 \rvert$ giảm từ $2 \cdot 10^{-3}$ xuống $2 \cdot 10^{-8}$ rồi xuống dưới $10^{-22}$, đó là tốc độ bậc ba của phép dịch Wilkinson trên một ma trận đối xứng. Các giá trị kỳ dị khớp với các giá trị của LAPACK tới $10^{-14}$, và `TestAgainstJacobi` so sánh chúng với SVD Jacobi một phía của A1.

::: figure fig:svdc-convergence {fig=c3-svdc-convergence width=0.9}
Thuật toán Golub-Reinsch trên một ma trận cỡ $10 \times 8$. Các chấm cho thấy $\lvert f_{\mathrm{last}} \rvert$, phần tử đường chéo trên cuối cùng của khối đang xử lý, sau mỗi bước. Mỗi loạt được ghi nhãn bằng phần tử đó, từ $f_7$ xuống $f_1$. Một loạt kết thúc khi phần tử vượt qua phép thử hạ bậc @eq:svdc-deflate. Đường nét đứt đánh dấu $\varepsilon_{\mathrm{mach}}$.
:::

Theo @thm:svdc-perturbation và tính ổn định của các phép quay, toàn bộ thuật toán tính các giá trị kỳ dị của $A + E$ với $\lVert E \rVert_2$ là một bội vừa phải của $u \lVert A \rVert_2$. Mỗi $\sigma_i$ có sai số tuyệt đối khoảng $u \sigma_1$.

## Các giá trị kỳ dị nhỏ với độ chính xác tương đối cao

Với một ma trận hai đường chéo, điều đúng còn mạnh hơn. Các giá trị kỳ dị của nó được các phần tử của nó xác định với độ chính xác tương đối cao, kể cả các giá trị nhỏ.

::: theorem thm:svdc-demmel-kahan (Demmel và Kahan) {lean="none: the proof uses the minimax characterization of the ordered singular values and a scaling of the entries one at a time, and Mathlib has no ordered singular values"}
Cho $B$ là ma trận hai đường chéo trên với các giá trị kỳ dị $\sigma_1 \ge \dots \ge \sigma_n$. Cho $\tilde B$ có các phần tử $\alpha_{ij} b_{ij}$ với $\alpha_{ij} \ne 0$, và cho $\alpha = \prod \max(\lvert \alpha_{ij} \rvert, 1/\lvert \alpha_{ij} \rvert)$ lấy trên $2n - 1$ phần tử. Khi đó các giá trị kỳ dị $\tilde \sigma_i$ của $\tilde B$ thỏa $\sigma_i / \alpha \le \tilde \sigma_i \le \alpha \sigma_i$.
:::

Nếu mọi phần tử có sai số tương đối không quá $\eta$, thì $\alpha \le (1 - \eta)^{1 - 2n}$, khoảng $1 + 2 n \eta$. Để hưởng lợi từ điều này, thuật toán chỉ được thay đổi mỗi phần tử một lượng tương đối nhỏ. Một bước có dịch trừ đi $\mu$ và có thể làm mất các giá trị nhỏ. Bước không dịch, với $\mu = 0$, có thể viết sao cho mọi phần tử mới được tính bằng tích, thương và căn bậc hai của tổng các bình phương, không có phép trừ nào. Demmel và Kahan chứng minh rằng nó tính mọi giá trị kỳ dị với sai số tương đối bị chặn bởi một hàm vừa phải của $n$ nhân với $u$ [@demmel1990]. `ZeroShiftStep` là bước này, và dòng 6 dùng nó khi phép dịch không đáng kể. Với ma trận phân cấp có $d_i = 10^{-2(i - 1)}$ và $f_i = 10^{1 - 2i}$, $n = 8$, các giá trị kỳ dị trải từ khoảng 1 xuống khoảng $10^{-14}$. Phép thử `TestZeroShift` kiểm tra rằng tích các giá trị tính được bằng $\lvert \det B \rvert = \prod \lvert d_i \rvert$ tới $10^{-13}$.

A1 đã đưa ra một phương pháp khác, SVD Jacobi một phía (@alg:svd-jacobi). Nó quay từng cặp cột của $A$ cho tới khi chúng trực giao, và khi đó các chuẩn cột là các giá trị kỳ dị. Phương pháp này đơn giản hơn và chậm hơn Golub-Reinsch, và nó cũng chính xác theo nghĩa tương đối với một số ma trận có tỉ lệ xấu.

::: check chk:svdc-golub-reinsch
1. Phép quay đầu tiên của một bước ẩn phụ thuộc vào những phần tử nào của $B$?
2. Vì sao phép thử hạ bậc so sánh $f_i$ với các phần tử lân cận $d_i$ và $d_{i + 1}$ chứ không với $\lVert B \rVert$?
3. Vì sao bước không dịch giữ được độ chính xác tương đối cao còn bước có dịch thì có thể không?
:::
