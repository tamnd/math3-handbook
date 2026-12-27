---
title: Các phân tích không đầy đủ
source: content/C3-numerical-linear-algebra/13-preconditioning/04-pcd-incomplete.md
source_hash: "6f759236"
translator: agent
reviewed_by: ""
---

Chương 8 đã phân tích chính xác một ma trận thưa và chống lại phần lấp đầy bằng các thứ tự tốt. Một phân tích không đầy đủ thì từ bỏ tính chính xác. Nó tính $L$ và $U$ trên một cấu trúc thưa cho trước và bỏ mọi phần tử rơi ra ngoài cấu trúc đó. Kết quả $M = L U$ rẻ khi áp dụng và gần $A$ ở những chỗ $A$ lớn.

## Phân tích trên một cấu trúc thưa

::: definition def:pcd-ilu0 (LU không đầy đủ trên một cấu trúc thưa)
Cho $\mathcal{S}$ là một tập các vị trí $(i, j)$ chứa đường chéo. Một **phân tích LU không đầy đủ** của $A$ trên $\mathcal{S}$ là một ma trận tam giác dưới đơn vị $L$ và một ma trận tam giác trên $U$ với $l_{ij} = u_{ij} = 0$ khi $(i, j) \notin \mathcal{S}$ và $(L U)_{ij} = a_{ij}$ khi $(i, j) \in \mathcal{S}$. Khi $\mathcal{S}$ là cấu trúc thưa của $A$ cùng với đường chéo, nó được gọi là ILU(0).
:::

::: lean def:pcd-ilu0
:::

Vậy $A = L U - R$, trong đó phần dư $R$ bằng không trên $\mathcal{S}$. Khi $A$ và $\mathcal{S}$ đối xứng và phân tích tồn tại với đường chéo $D$ của $U$ dương, thì $U = D L^{\mathsf T}$ do tính duy nhất, và $M = (L D^{1/2})(L D^{1/2})^{\mathsf T}$. Đây là **phân tích Cholesky không đầy đủ**, IC(0) với cấu trúc thưa của $A$. Nó không lưu nhiều hơn $A$, và một lần giải với $M$ là một phép thế xuôi và một phép thế ngược.

Các nhân tử đến từ phép khử Gauss bỏ qua mọi phép cập nhật ngoài $\mathcal{S}$. Dạng theo hàng dưới đây, thứ tự IKJ, hoàn tất hàng $i$ của $L$ và $U$ trước khi bắt đầu hàng $i + 1$.

::: algorithm alg:pcd-ic0 (IC(0) và ILU(0) theo thứ tự IKJ)
1. với $i = 2, \dots, n$
2. | với $k = 1, \dots, i - 1$ mà $(i, k) \in \mathcal{S}$, theo thứ tự tăng dần
3. | | $a_{ik} \leftarrow a_{ik} / a_{kk}$
4. | | với $j = k + 1, \dots, n$ mà $(i, j) \in \mathcal{S}$: $\ a_{ij} \leftarrow a_{ij} - a_{ik} a_{kj}$
5. $L$ là phần tam giác dưới ngặt cùng đường chéo đơn vị, $U$ là phần tam giác trên
:::

Mỗi phép cập nhật ở dòng 4 trừ đi một số hạng $l_{ik} u_{kj}$ của $(L U)_{ij}$, và mọi số hạng như vậy với $(i, j) \in \mathcal{S}$ và $u_{kj} \ne 0$ đều bị trừ. Vậy $(L U)_{ij} = a_{ij}$ trên $\mathcal{S}$. Trên bài toán mẫu, $\mathcal{S}$ có năm đường chéo, và IC(0) cho các số bước của @fig:pcd-opening.

Phân tích Cholesky không đầy đủ cải biên của Gustafsson không vứt bỏ các phép cập nhật bị bỏ qua [@gustafsson1978].

::: algorithm alg:pcd-mic (Cholesky không đầy đủ cải biên)
1. như @alg:pcd-ic0, nhưng ở dòng 4 chạy qua mọi $j > k$ mà $u_{kj} \ne 0$
2. | nếu $(i, j) \in \mathcal{S}$: $\ a_{ij} \leftarrow a_{ij} - a_{ik} a_{kj}$
3. | ngược lại: $\ a_{ii} \leftarrow a_{ii} - a_{ik} a_{kj}$
:::

Giờ đây mỗi phần tử bị bỏ đi được chuyển về đường chéo của hàng chứa nó, nên tổng mỗi hàng của $R$ bằng không, và $L U e = A e$ với vectơ $e$ gồm toàn số 1. Đây là **phân tích Cholesky không đầy đủ cải biên**, MIC. Các vectơ riêng trơn làm CG chậm gần như là hằng trên vài điểm lân cận, nên một nhân tử chính xác trên các vectơ hằng xử lý chúng tốt.

## Sự tồn tại với các ma trận M

Với một ma trận đối xứng xác định dương tổng quát, một phần tử trụ có thể âm. Lấy
$$ A = \begin{pmatrix} 3 & -2 & 0 & 2 \\ -2 & 3 & -2 & 0 \\ 0 & -2 & 3 & -2 \\ 2 & 0 & -2 & 3 \end{pmatrix} , $$ {#eq:pcd-breakdown}
có các trị riêng $3 \pm 2 \sqrt{2} > 0$. IC(0) bỏ phần lấp đầy $4/3$ tại các vị trí $(2, 4)$ và $(4, 2)$, và các phần tử trụ của nó là $3$, $5/3$, $3/5$ và $-5$. Vậy $M = L U$ không xác định dương, và phép khai căn của IC(0) thất bại. Meijerink và van der Vorst đã tìm ra lớp ma trận mà ở đó điều này không thể xảy ra [@meijerink1977].

::: theorem thm:pcd-meijerink (Meijerink và van der Vorst) {lean="none: chứng minh là một phép quy nạp theo các bước của phép khử không đầy đủ với các tính chất ma trận M của thm:cit-m-matrix, cũng chưa được phát biểu"}
Cho $A$ là một ma trận M (@def:cit-m-matrix) và cho $\mathcal{S}$ chứa đường chéo. Khi đó phân tích LU không đầy đủ của $A$ trên $\mathcal{S}$ tồn tại, các phần tử trụ $u_{kk}$ của nó dương, và $L$ và $U$ là các ma trận M. Hơn nữa, $A = L U - R$ với $R \ge 0$ là một phép tách chính quy, nên $\rho((L U)^{-1} R) < 1$. Nếu $A$ đối xứng và $\mathcal{S}$ đối xứng thì IC trên $\mathcal{S}$ tồn tại.
:::

::: proof
Hai sự kiện về ma trận Z đến từ các dạng của @thm:cit-m-matrix. Thứ nhất, một ma trận Z $B \ge S$ với $S$ là một ma trận M là một ma trận M. Thật vậy, lấy $x > 0$ với $S x > 0$ (dạng 3); khi đó $B x \ge S x > 0$. Thứ hai, phần bù Schur của một ma trận M là một ma trận M. Viết $S = \begin{pmatrix} a & u^{\mathsf T} \\ v & C \end{pmatrix}$ với $a > 0$ và $u, v \le 0$. Các phần tử ngoài đường chéo của $C - v u^{\mathsf T} / a$ không lớn hơn các phần tử tương ứng của $C$, nên nó là một ma trận Z. Nghịch đảo của nó là khối cuối của $S^{-1} \ge 0$, nên nó là một ma trận M theo dạng 2.

Giờ ta khử theo từng cột, cách này cho cùng các nhân tử như @alg:pcd-ic0, vì một phần tử $(i, j)$ không được dùng trước bước $\min(i, j)$. Cho $S_1 = A$. Ở bước $k$, phần bù Schur hiện tại $S_k$ là một ma trận M. Đặt bằng không các phần tử của hàng đầu và cột đầu của nó có vị trí nằm ngoài $\mathcal{S}$. Các phần tử này nằm ngoài đường chéo và không dương, nên kết quả là $\tilde{S}_k = S_k + R_k$ với $R_k \ge 0$. Theo sự kiện thứ nhất, $\tilde{S}_k$ là một ma trận M, nên đường chéo của nó dương. Hàng đầu của nó là hàng $k$ của $U$, với phần tử trụ $u_{kk} > 0$. Cột đầu của nó chia cho $u_{kk}$ là cột $k$ của $L$. Cả hai đều không dương ngoài đường chéo. Khi đó $S_{k + 1}$ là phần bù Schur của $\tilde{S}_k$, một ma trận M theo sự kiện thứ hai.

Vậy $L U = A + R$, trong đó $R \ge 0$ gom các $R_k$ lại. Một ma trận Z tam giác với đường chéo dương có dạng $D(I - N)$ với $N \ge 0$ lũy linh, và nghịch đảo $(I + N + \dots + N^{n - 1}) D^{-1}$ của nó không âm. Vậy $L^{-1}, U^{-1} \ge 0$ và $(L U)^{-1} \ge 0$. Phép tách $A = L U - R$ là chính quy, và $A^{-1} \ge 0$, nên @thm:cit-regular-splitting cho $\rho((L U)^{-1} R) < 1$. Trong trường hợp đối xứng, $U = D L^{\mathsf T}$ với $D > 0$.
:::

Ma trận 5 điểm là một ma trận M (@prop:cit-five-point-m), nên IC(0) và mọi phân tích không đầy đủ của nó đều tồn tại. Ma trận @eq:pcd-breakdown có các phần tử dương $a_{14} = a_{41} = 2$, nên nó không phải là một ma trận Z.

## Các mức lấp đầy và ngưỡng bỏ

Một cấu trúc thưa lớn hơn cho một $M$ tốt hơn với chi phí cao hơn. Cách cổ điển để mở rộng $\mathcal{S}$ là đếm xem mỗi phần tử lấp đầy gián tiếp đến mức nào.

::: definition def:pcd-ilu-level (Mức lấp đầy) {lean="none: một định nghĩa qua các bước của phép khử, được viết như một quy tắc cập nhật bằng mã giả"}
**Mức lấp đầy** $\operatorname{lev}_{ij}$ được định nghĩa như sau. Gán cho mỗi phần tử khác không và mỗi phần tử đường chéo của $A$ mức 0 và cho mọi vị trí khác mức $\infty$. Khi phép khử cập nhật $a_{ij}$ bằng $a_{ik} a_{kj}$, đặt $\operatorname{lev}_{ij} \leftarrow \min(\operatorname{lev}_{ij}, \operatorname{lev}_{ik} + \operatorname{lev}_{kj} + 1)$. ILU($p$) giữ các vị trí có mức không lớn hơn $p$.
:::

Mức là một khoảng cách trên đồ thị. Một phần tử lấp đầy tạo ra từ hai phần tử của $A$ có mức 1. Tổng quát, $\operatorname{lev}_{ij}$ là số đỉnh trong nhỏ nhất trên một đường đi lấp đầy từ $i$ đến $j$ theo nghĩa của @thm:spm-fill-path. Vậy ILU($p$) giữ các đường đi lấp đầy có không quá $p$ đỉnh trong, và ILU($\infty$) là phân tích LU chính xác. @fig:pcd-ilu-pattern cho thấy các nhân tử với lưới $8 \times 8$. Tính cả đường chéo đơn vị, $L$ có 176, 225 và 267 phần tử khác không với các mức 0, 1 và 2, so với 519 của nhân tử chính xác. Mức 0 là tam giác dưới của $A$.

::: figure fig:pcd-ilu-pattern {fig=c3-pcd-ilu-pattern width=0.95}
Các cấu trúc thưa của $L + U$ với ma trận 5 điểm của lưới $8 \times 8$, $n = 64$: ILU(0), ILU(1), ILU(2) và các nhân tử chính xác. $L$ có 176, 225, 267 và 519 phần tử khác không. Mỗi mức 1 và 2 thêm một đường chéo vào $L$, ở các độ lệch 7 và 6, và đường chéo đối xứng của nó vào $U$.
:::

Các mức chỉ nhìn vào cấu trúc thưa, không nhìn vào độ lớn của các phần tử. Với những ma trận còn xa mới chéo trội, các phần tử nhỏ có thể được giữ còn các phần tử lớn lại bị bỏ. Phương pháp ngưỡng ILUT bỏ theo độ lớn [@saad2003].

::: algorithm alg:pcd-ilu (ILU(0), ILU($p$) và ILUT)
1. với $i = 1, \dots, n$: $\ w \leftarrow$ hàng $i$ của $A$, và $\tau_i \leftarrow \tau \lVert a_i \rVert_2$ cho ILUT
2. | với mỗi $k < i$ mà $w_k \ne 0$, theo thứ tự tăng dần
3. | | $w_k \leftarrow w_k / u_{kk}$; với ILUT, nếu $\lvert w_k \rvert < \tau_i$, đặt $w_k \leftarrow 0$ và chuyển sang $k$ tiếp theo
4. | | $w_j \leftarrow w_j - w_k u_{kj}$ với $j > k$, trong đó ILU($p$) chỉ giữ một phần tử lấp đầy mới nếu mức của nó không lớn hơn $p$
5. | với ILUT, bỏ mỗi $w_j$ mà $j \ne i$ và $\lvert w_j \rvert < \tau_i$
6. | hàng $i$ của $L$ là $w_j$ với $j < i$, hàng $i$ của $U$ là $w_j$ với $j \ge i$
:::

ILUT của Saad còn giữ không quá một số phần tử cho trước trên mỗi hàng. Chương trình của ta chỉ dùng ngưỡng. @fig:pcd-ilut chạy GMRES với tiền điều kiện phải trên ma trận đối lưu-khuếch tán của @fig:pcd-flexible. Tỉ số lấp đầy đếm số phần tử được lưu của $L$ và $U$ chia cho số phần tử của $A$. ILU(0), ILU(1) và ILU(2) cần 15, 10 và 9 bước. ILUT đi từ 13 bước tại $\tau = 3 \times 10^{-2}$ đến 4 bước tại $\tau = 10^{-4}$ với tỉ số lấp đầy 4.47. Tại $\tau = 0.1$, nó giữ tỉ số lấp đầy 0.205 và cần 68 bước, bằng với khi không có bộ tiền điều kiện.

::: figure fig:pcd-ilut {fig=c3-pcd-ilut width=0.85}
Số bước GMRES để đạt $10^{-8}$ theo tỉ số lấp đầy. ILU(0), ILU(1) và ILU(2) cần 15, 10 và 9 bước, và ILUT với $\tau$ từ $3 \times 10^{-2}$ đến $10^{-4}$ cần 13, 13, 9, 6 và 4 bước. Không có bộ tiền điều kiện, GMRES cần 68 bước.
:::

## Số điều kiện tăng như thế nào

@fig:pcd-kappa-h cho thấy $\kappa(M^{-1} A)$ trên lưới $m \times m$ với $m = 7, 15, 31, 63$. Không có bộ tiền điều kiện, $\kappa$ tăng khoảng 4 lần khi $h$ giảm một nửa, như $h^{-2}$. Với IC(0), các tỉ số là 3.24, 3.76 và 3.94, nên IC(0) làm giảm hằng số và giữ nguyên bậc $h^{-2}$. Với MIC, chúng xấp xỉ 2. Tại $m = 63$, $\kappa$ là 1659.38, 147.53 và 19.58. Gustafsson đã chứng minh bậc $h^{-1}$ với một thay đổi nhỏ của đường chéo.

::: theorem thm:pcd-mic (Gustafsson) {lean="none: phát biểu có một hằng số không phụ thuộc h trên một họ lưới và dẫn chứng minh từ tài liệu, còn trường hợp tổng quát có một hệ số trơn mà bài không làm rõ"}
Cho $A$ là ma trận 5 điểm của bài toán mẫu và $c > 0$ cố định. Cho $M$ là phân tích MIC của $A + c h^{2} \operatorname{diag}(A)$. Khi đó $\kappa(M^{-1} A) \le C h^{-1}$ với $C$ không phụ thuộc vào $h$. Tổng quát hơn, điều này đúng với các rời rạc hóa 5 điểm của $-\nabla \cdot (a \nabla u)$ với $a > 0$ trơn [@gustafsson1978].
:::

Ta phát biểu điều này mà không chứng minh. Chương trình của ta dùng $c = 0$. Trong các lần chạy của ta, trường hợp này cũng cho thấy bậc $h^{-1}$ (@fig:pcd-kappa-h). Theo @prop:cgm-steps, $\kappa = O(h^{-1})$ nghĩa là $O(h^{-1/2})$ bước so với $O(h^{-1})$ bước của IC(0).

::: figure fig:pcd-kappa-h {fig=c3-pcd-kappa-h width=0.85}
$\kappa(M^{-1} A)$ theo $1/h$ trên các thang lôgarit với bài toán mẫu khi không có bộ tiền điều kiện, với IC(0), MIC và SSOR tại $\omega_{\mathrm{opt}}$. Hai đường đầu có độ dốc gần 2, hai đường sau gần 1. Tại $m = 63$, các giá trị là 1659.38, 147.53, 19.58 và 16.20.
:::

## Cholesky không đầy đủ trong C1 {#sec:pcd-link-c1 link=C1}

C1 đã gặp IC(0) trên bài toán mẫu (@fig:itm-preconditioning) và tính đường chéo của nó bằng một hệ thức truy hồi tiến tới $\sqrt{2 + \sqrt{2}}$. Tính dương của các phần tử trụ đó là trường hợp riêng của @thm:pcd-meijerink với ma trận 5 điểm. C1 đếm được 52 bước so với 119 khi $m = 64$, và ở đây ta đếm được 51 so với 118 khi $m = 63$. @thm:pcd-mic giải thích nhận xét của C1 rằng MIC cải thiện bậc.

::: check chk:pcd-incomplete
1. Phần tử lấp đầy tạo ra từ hai phần tử của $A$ có mức bao nhiêu?
2. Vì sao MIC giữ được $L U e = A e$?
3. Vì sao @thm:pcd-meijerink không áp dụng được cho ma trận @eq:pcd-breakdown?
:::
