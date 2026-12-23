---
title: "Không còn mã hoàn hảo nào khác"
source: content/D5-coding-theory/03-hamming-golay/07-hgol-perfect.md
source_hash: "1b71bbda"
translator: agent
reviewed_by: ""
---

Ta đã có hai họ và hai ngoại lệ. Khi kích thước của bảng chữ cái là một lũy thừa của số nguyên tố, việc tìm kiếm thêm đã hoàn tất.

::: theorem thm:hgol-perfect-classification (Tham số của các mã hoàn hảo) {lean="none: the theorem of Tietavainen and van Lint is not in Mathlib; the proof is long"}
Cho $q$ là một lũy thừa của số nguyên tố, và cho $C$ là một mã hoàn hảo độ dài $n$ trên một bảng chữ cái có $q$ chữ cái. Giả sử $C$ không tầm thường, tức là nó có ít nhất hai từ, không phải toàn bộ không gian, và không phải là một mã lặp nhị phân độ dài lẻ, sai khác một phép tương đương. Khi đó độ dài, số từ và khoảng cách tối thiểu $(n, M, d)$ của nó trùng với các tham số của

1. một mã Hamming: $n = (q^r - 1)/(q - 1)$ với $r \ge 2$, $M = q^{n-r}$ và $d = 3$;
2. mã Golay nhị phân: $q = 2$ và $(23, 2^{12}, 7)$; hoặc
3. mã Golay tam phân: $q = 3$ và $(11, 3^6, 5)$.
:::

Ở đây mã $C$ không nhất thiết tuyến tính. Ta không chứng minh định lý này. A. Tietäväinen đã hoàn tất chứng minh vào năm 1973 [@tietavainen1973]. Phần ghi chú ở cuối chương nêu tên những người khác đã góp phần vào chứng minh. @fig:hgol-perfect vẽ danh sách này.

::: figure fig:hgol-perfect {fig=d5-hgol-perfect width=1}
Tham số của các mã hoàn hảo với $2 \le n \le 100$ và có ít nhất hai từ, trên các bảng chữ cái có $q = 2, 3, 4, 5, 7, 8, 9$ chữ cái, không kể các không gian toàn phần. Thang ngang là thang lôgarit. Các mã lặp tầm thường nằm trên đường cong $d = n$, và các mã Hamming nằm trên đường thẳng $d = 3$. Hai mã Golay là những điểm duy nhất còn lại.
:::

## Phép đếm còn để ngỏ điều gì

Với một mã tuyến tính, @eq:hgol-perfect-count đòi hỏi $V_q(n, t)$ là một lũy thừa của $q$. Một chương trình ngắn tìm các độ dài nhị phân $n < 5000$ có tính chất này, với $n > 2t + 1$ để bỏ qua các mã tầm thường. Với $t = 3$, nó chỉ tìm được $n = 23$. Với $t = 2$, nó chỉ tìm được $n = 90$, khi đó $V_2(90, 2) = 1 + 90 + 4005 = 2^{12}$. Vậy phép đếm cho phép một mã $[90, 78, 5]$. Mã này không tồn tại. Golay đã thấy cả hai sự kiện này vào năm 1949, và @exr:hgol-golay-note đi theo lập luận của ông.

Công cụ chính cho định lý là một điều kiện thứ hai, do S. P. Lloyd tìm ra năm 1957. Nếu tồn tại một mã hoàn hảo bán kính $t$ và độ dài $n$ trên $q$ chữ cái thì một đa thức nhất định bậc $t$ có $t$ nghiệm nguyên khác nhau nằm giữa 1 và $n$. Đa thức này chỉ phụ thuộc vào $n$, $t$ và $q$. Với $t = 1$, nó là $1 + n(q - 1) - q x$. Với một mã Hamming, ta có $1 + n(q - 1) = q^r$, nên nghiệm là $x = q^{r-1}$, chính là trọng số của mã đơn hình. Với $\mathcal{G}_{23}$, các nghiệm là 8, 12 và 16, còn với $\mathcal{G}_{11}$ chúng là 6 và 9. Với $n = 90$, $t = 2$ và $q = 2$, các nghiệm là nghiệm của $x^2 - 91x + 2048$. Biệt thức của nó là $91^2 - 4 \cdot 2048 = 89$, không phải một số chính phương. Vậy không có mã hoàn hảo nào với các số này, dù tuyến tính hay không. Chương 10 định nghĩa các đa thức này.

## Điều mà định lý không nói

- Một mã tuyến tính có các tham số của một mã Hamming thì là một mã Hamming. Nó có $d = 3$, nên các cột của ma trận kiểm tra của nó nằm trong các lớp khác nhau (@thm:lcod-columns). Số cột bằng số lớp, nên mỗi lớp có đúng một cột.
- Một mã không tuyến tính có thể có cùng các tham số. Với $q = 2$ và $n = 7$, mọi mã như vậy đều tương đương với mã Hamming nếu ta cho phép cộng thêm một từ cố định. Với $n = 15$, có nhiều mã khác. P. Östergård và O. Pottonen đã dùng máy tính để đếm được 5983 mã nhị phân hoàn hảo độ dài 15 đôi một không tương đương, và chỉ một trong số đó là mã Hamming.
- Các mã Golay là duy nhất. Năm 1968, V. Pless chứng minh rằng một mã tuyến tính có các tham số của một mã Golay thì tương đương với mã đó [@pless1968]. Năm 1975, P. Delsarte và J.-M. Goethals đã bỏ được chữ “tuyến tính”.
- Với các bảng chữ cái có kích thước không phải là lũy thừa của số nguyên tố, chẳng hạn $q = 6$, chưa ai biết một mã hoàn hảo không tầm thường nào. Với $t = 1$ và $t = 2$, câu hỏi này còn mở trong trường hợp tổng quát.

## Các từ trọng số 8

Lấy năm trong 24 vị trí. Nếu hai từ trọng số 8 cùng có chữ số 1 tại năm vị trí này thì tổng của chúng có trọng số không quá $3 + 3 = 6$. Khoảng cách tối thiểu là 8, nên điều này không thể xảy ra. Vậy mỗi tập năm vị trí nằm trong tập các chữ số 1 của nhiều nhất một từ trọng số 8. Cả 759 từ phủ
$$ 759 \binom{8}{5} = 759 \cdot 56 = 42504 = \binom{24}{5} $$ {#eq:hgol-octads}
tập năm vị trí, tức là tất cả các tập như vậy. Vậy từ đó luôn tồn tại, và có đúng một từ. Bảy bộ ba của @fig:hgol-lines làm điều tương tự cho các cặp điểm: mỗi cặp nằm trong đúng một bộ ba. Chương 11 nghiên cứu các hệ tập như vậy.

## Trong thực tế

Hai tàu thăm dò Voyager đã dùng mã $\mathcal{G}_{24}$ tại Sao Mộc và Sao Thổ, trong các năm 1979 đến 1981. Mã này bảo vệ dữ liệu của các thiết bị khác ngoài máy ảnh, cùng với một mã thứ hai là mã trong. Mã Golay thêm một bit kiểm tra cho mỗi bit dữ liệu. Với Sao Thiên Vương và Sao Hải Vương, một mã Reed-Solomon đã thay thế nó, mã này thêm khoảng một bit kiểm tra cho mỗi bảy bit dữ liệu. Các mã Reed-Solomon là chủ đề của Chương 7.

## Những gì chương này chưa đề cập

Ta đã giải mã các mã Golay bằng một bảng các đại diện. Những bộ giải mã khác dùng tính đối xứng của mã. Nhóm tự đẳng cấu của $\mathcal{G}_{24}$ là một nhóm đơn mà Chương 6 sẽ gọi tên khi tìm lại $\mathcal{G}_{23}$ dưới dạng một mã cyclic. Ta chưa chứng minh các phân bố trọng số, @thm:hgol-perfect-classification, hay tính duy nhất của các mã Golay.

## Mặt phẳng bảy điểm {#sec:hgol-link-g2 link=G2}

Bảy vectơ của $\mathbb{F}_2^3$ và bảy bộ ba của @fig:hgol-lines là các điểm và các đường thẳng của [[fano-plane|mặt phẳng Fano]]. Trong G2, đây là [[finite-projective-plane|mặt phẳng xạ ảnh hữu hạn]] nhỏ nhất. Các cột của ma trận kiểm tra của $\operatorname{Ham}(3, q)$ là các điểm của mặt phẳng xạ ảnh trên $\mathbb{F}_q$, và các vị trí bằng không của một từ thuộc mã đơn hình là các điểm của một đường thẳng.

## Bình phương modulo một số nguyên tố {#sec:hgol-link-t1 link=T1}

Tập các bình phương modulo 11 và modulo 5 là các [[quadratic-residue|thặng dư bậc hai]] của T1. Chứng minh của @prop:hgol-golay-self-dual dùng sự kiện $-1$ không phải là bình phương modulo 11, và tính đối xứng của $S$ dùng sự kiện $-1$ là bình phương modulo 5. T1 chứng minh quy tắc tổng quát: với một số nguyên tố lẻ $p$, số $-1$ là bình phương modulo $p$ khi và chỉ khi $p$ chia 4 dư 1.

::: check chk:hgol-perfect
1. Trong các bộ tham số $(13, 3^{10}, 3)$, $(8, 2^4, 4)$, $(5, 2, 5)$ và $(12, 3^6, 6)$ trên lần lượt $q = 3, 2, 2, 3$ chữ cái, bộ nào thuộc về một mã hoàn hảo?
2. Với những giá trị $r$ nào thì $\operatorname{Ham}(r, 2)$ là một mã hoàn hảo tầm thường?
3. Có bao nhiêu từ trọng số 8 của $\mathcal{G}_{24}$ có chữ số 1 tại vị trí 1? Hãy dùng sự kiện mọi vị trí đều nằm trong cùng một số lượng từ như vậy.
:::
