---
title: "Lấy trung bình trên một nhóm con chuẩn tắc abel"
source: content/A15-finite-group-theory/03-schur-zassenhaus-hall/02-schz-abelian.md
source_hash: "89ac4bcd"
translator: agent
reviewed_by: ""
---

Cho $N$ là một nhóm con chuẩn tắc của $G$, và chọn một phần tử trong mỗi lớp kề của $N$. Tích của hai phần tử được chọn nằm trong đúng lớp kề cần có, nhưng nói chung nó không phải là phần tử được chọn ở đó. Có thể chọn sao cho các phần tử được chọn tạo thành một nhóm con hay không? Đây chính là câu hỏi $N$ có phần bù hay không. Nếu $N$ là abel, ta gom được các sai lệch của một cách chọn dở vào một phần tử của $N$. Nếu chia được cho số lớp kề, ta sửa được các sai lệch ấy.

## Hiệu của hai hệ đại diện

Cho $N$ là một nhóm con chuẩn tắc abel của $G$, và cho $m = |G : N|$. Một *hệ đại diện* (transversal) của $N$ là một tập con của $G$ có đúng một phần tử trong mỗi lớp kề của $N$. Vì $N$ chuẩn tắc, các lớp kề trái và các lớp kề phải là như nhau. Với hai hệ đại diện $S$ và $T$, đặt
$$
d(S, T) = \prod st^{-1} ,
$$ {#eq:schz-difference}
trong đó tích chạy trên $m$ cặp $s \in S$, $t \in T$ thỏa mãn $sN = tN$. Mỗi nhân tử nằm trong $N$. Vì $N$ là abel, thứ tự của các nhân tử không quan trọng.

Nếu $T$ là một hệ đại diện và $g \in G$, thì $gT$ và $Tg$ cũng là các hệ đại diện. Hàm $d$ tuân theo ba quy tắc, với các hệ đại diện $S$, $T$, $U$, với $g \in G$ và với $n \in N$:
$$
d(S, T)\,d(T, U) = d(S, U), \qquad d(gS, gT) = g\,d(S, T)\,g^{-1}, \qquad d(nS, T) = n^m\,d(S, T) .
$$ {#eq:schz-difference-rules}
Quy tắc thứ nhất đúng vì $(st^{-1})(tu^{-1}) = su^{-1}$. Với quy tắc thứ hai, các cặp của $gS$ và $gT$ là các cặp $(gs, gt)$, và $gs(gt)^{-1} = g(st^{-1})g^{-1}$. Với quy tắc thứ ba, mỗi nhân tử trong $m$ nhân tử $st^{-1}$ trở thành $nst^{-1}$.

::: theorem thm:schz-abelian (Nhóm con chuẩn tắc abel có cấp nguyên tố cùng nhau với chỉ số) {lean="none: Mathlib có phát biểu thứ nhất với tên Subgroup.exists_right_complement'_of_coprime, cho mọi nhóm con chuẩn tắc, và không có phát biểu thứ hai"}
Cho $N$ là một nhóm con chuẩn tắc abel của một nhóm hữu hạn $G$, và cho $|N|$ nguyên tố cùng nhau với $|G : N|$. Khi đó $N$ có một phần bù trong $G$. Nếu $H$ và $K$ là hai phần bù của $N$, thì $K = nHn^{-1}$ với một $n \in N$ nào đó.
:::

::: proof
Kế hoạch là cố định một hệ đại diện $T$, rồi lấy các phần tử $g$ dịch chuyển nó với hiệu bằng 1.

Vì $m = |G : N|$ nguyên tố cùng nhau với $|N|$, ánh xạ $n \mapsto n^m$ là một song ánh của nhóm abel $N$. Thật vậy, nếu $n^m = 1$ thì cấp của $n$ là ước của cả $m$ và $|N|$, nên $n = 1$, và ánh xạ này là một đồng cấu.

*Sự tồn tại.* Cho $T$ là một hệ đại diện, và đặt
$$
H = \{g \in G : d(gT, T) = 1\} .
$$ {#eq:schz-stabilizer}
Với $g, h \in H$, các quy tắc cho $d(ghT, T) = d(ghT, gT)\,d(gT, T) = g\,d(hT, T)\,g^{-1} \cdot 1 = 1$. Vậy $H$ đóng với phép nhân, và nó là một nhóm con vì $G$ hữu hạn. Với $n \in N \cap H$, ta có $1 = d(nT, T) = n^m$, nên $n = 1$. Bây giờ cho $g \in G$. Chọn $n \in N$ với $n^m = d(gT, T)^{-1}$. Khi đó $d(ngT, T) = n^m\,d(gT, T) = 1$. Vậy $ng \in H$ và $g \in NH$. Do đó $H$ là một phần bù.

*Tính liên hợp.* Hai phần bù $H$ và $K$ là các hệ đại diện của $N$. Chọn $n \in N$ với $n^m = d(H, K)^{-1}$, để $d(nH, K) = 1$. Cho $k \in K$. Vì $kK = K$, quy tắc thứ hai cho
$$
d(knH, K) = d(knH, kK) = k\,d(nH, K)\,k^{-1} = 1 .
$$
Viết $n^{-1}kn = xh$ với $x \in N$ và $h \in H$. Khi đó $knH = nxhH = xnH$, vì $N$ là abel. Vậy $1 = d(xnH, K) = x^m\,d(nH, K) = x^m$, và $x = 1$. Do đó $n^{-1}kn \in H$ với mọi $k \in K$. Điều này nói rằng $n^{-1}Kn \le H$, và cả hai nhóm có cấp $m$. Vậy $K = nHn^{-1}$.
:::

Chứng minh này chia cho $m$ trong nhóm $N$, giống như chứng minh của định lý Maschke chia cho cấp của một nhóm trong một trường. A10 có một chứng minh khác, trong đó $d$ trở thành một tổng trên một đối chu trình (@thm:grco-schur-zassenhaus).

::: example ex:schz-averaging (Một cách chọn dở trong một nhóm cấp 21)
Cho $G$ là nhóm các ánh xạ $x \mapsto ax + b$ của $\mathbb{Z}/7$ với $a \in \{1, 2, 4\}$ và $b \in \mathbb{Z}/7$. Các phép tịnh tiến tạo thành nhóm con chuẩn tắc $N \cong \mathbb{Z}/7$ có chỉ số $m = 3$. Một lớp kề gồm bảy ánh xạ có cùng một giá trị của $a$. Ta cố ý chọn dở:
$$
t_1(x) = x, \qquad t_2(x) = 2x + 1, \qquad t_4(x) = 4x + 5 .
$$
Đây không phải là một nhóm con, vì $t_2t_2(x) = 4x + 3$.

Viết $N$ theo lối cộng, và cho $g(x) = ax + b$. Ánh xạ $gt_c$ đưa 0 đến $a\,t_c(0) + b$. Nó nằm trong lớp kề của $t_{ac}$. Vậy
$$
d(gT, T) = \sum_c \bigl(a\,t_c(0) + b - t_{ac}(0)\bigr) = 3b + (a - 1)(0 + 1 + 5) = 3\bigl(g(2) - 2\bigr) .
$$
Ở đây $2 = (0 + 1 + 5)/3$ là trung bình của ba ảnh của 0. Vậy nhóm @eq:schz-stabilizer là nhóm con ổn định của giá trị trung bình ấy. Nó gồm $x$, $2x + 5$ và $4x + 1$, xem @fig:schz-averaging.
:::

::: figure fig:schz-averaging {fig=a15-schz-averaging width=0.9}
Nhóm cấp 21 viết thành một bảng. Cột là hệ số $a$, và hàng là ảnh của 0. Các vòng tròn: ba ánh xạ được chọn, và chúng không tạo thành nhóm con. Đường nét đứt là trung bình 2 của các hàng của chúng. Các chấm đặc: các ánh xạ giữ cố định điểm 2. Chúng tạo thành một phần bù của $N$.
:::

## Định lý Gaschütz

Việc lấy trung bình còn làm được nhiều hơn. Cho $P$ nằm giữa $N$ và $G$, và giả sử ta biết một phần bù của $N$ trong $P$. Khi đó chỉ cần chỉ số $|G : P|$ nguyên tố cùng nhau với $|N|$. Với một $p$-nhóm $N$, điều này chuyển câu hỏi từ $G$ sang một nhóm con Sylow của $G$.

::: theorem thm:schz-gaschutz (Gaschütz) {lean="none: không có trong Mathlib"}
Cho $N$ là một $p$-nhóm con chuẩn tắc abel của một nhóm hữu hạn $G$, và cho $P$ là một $p$-nhóm con Sylow của $G$. Khi đó $N$ có một phần bù trong $G$ khi và chỉ khi $N$ có một phần bù trong $P$.
:::

::: proof
Nhóm $N$ nằm trong $P$, vì nó chuẩn tắc và nằm trong một $p$-nhóm con Sylow nào đó theo @thm:syl-second.

Cho $H$ là một phần bù của $N$ trong $G$. Theo @lem:schz-dedekind, $P = NH \cap P = N(H \cap P)$. Vậy $H \cap P$ là một phần bù của $N$ trong $P$.

Ngược lại, cho $B$ là một phần bù của $N$ trong $P$, nên $P = NB$ và $N \cap B = 1$. Kế hoạch là lặp lại chứng minh trước với các hệ đại diện tương thích với $B$, để $|G : N|$ nhân tử trở thành $m = |G : P|$ nhân tử. Ta gọi một hệ đại diện $S$ của $N$ trong $G$ là *tốt* nếu $SB = S$.

*Có một hệ đại diện tốt.* Cho $r_1, \dots, r_m$ là các phần tử đại diện của các lớp kề trái của $P$, và cho $S = r_1B \cup \dots \cup r_mB$. Khi đó $SB = S$. Các lớp kề của $N$ nằm trong $r_iP$ là các tập $r_ibN$ với $b \in B$, và chúng khác nhau khi $b$ khác nhau. Vậy $S$ có đúng một phần tử trong mỗi lớp kề ấy. Nếu $S$ tốt, thì $gS$ cũng tốt với mỗi $g \in G$.

*Hiệu.* Cho $S$ và $T$ tốt, và cho $s \in S$, $t \in T$ với $sN = tN$. Với $b \in B$, ta cũng có $sb \in S$ và $tb \in T$, và $sbN = tbN$. Ta có $sb(tb)^{-1} = st^{-1}$. Khi $b$ chạy trên $B$, các lớp kề $sbN$ chạy qua mọi lớp kề của $N$ trong $sP$. Vậy phần tử $st^{-1}$ của $N$ chỉ phụ thuộc vào lớp kề $sP$. Gọi $d(S, T)$ là tích của $m$ phần tử này, mỗi lớp kề trái của $P$ cho một phần tử. Các quy tắc @eq:schz-difference-rules đúng cho các hệ đại diện tốt với cùng chứng minh, và bây giờ với $m = |G : P|$.

*Phần bù.* Cho $T$ tốt, và cho $H = \{g \in G : d(gT, T) = 1\}$. Số $m$ nguyên tố cùng nhau với $p$, nên nguyên tố cùng nhau với $|N|$. Phần tồn tại của chứng minh trước chỉ dùng ba quy tắc và sự kiện này. Vậy $H$ là một phần bù của $N$ trong $G$.
:::

Nếu $|N|$ nguyên tố cùng nhau với $|G : N|$, thì $N = P$ và $B = 1$, và ta lại có phần thứ nhất của @thm:schz-abelian cho một $p$-nhóm $N$.

::: example ex:schz-gaschutz (Một trường hợp có phần bù và một trường hợp không có)
Trong $S_4$, cho $N = V_4$ là nhóm bốn Klein chuẩn tắc. 2-nhóm con Sylow $D_4$ là $V_4 \rtimes \langle (1\ 2) \rangle$. Vậy $V_4$ có một phần bù trong $S_4$, mặc dù 2 là ước của cả 4 và chỉ số 6. Nhóm con ổn định $S_3$ của một điểm là một phần bù như thế.

Nhóm $\mathrm{SL}_2(3)$ có cấp 24. Tâm của nó là $Z = \{1, -1\}$. Nó có phải là một tích $Z \times H$ với một nhóm con $H$ cấp 12 hay không? 2-nhóm con Sylow là $Q_8$, và trong đó $-1$ là phần tử duy nhất cấp 2. Vậy mọi nhóm con khác 1 của $Q_8$ đều chứa $Z$, và $Z$ không có phần bù trong $Q_8$. Theo @thm:schz-gaschutz, nó không có phần bù trong $\mathrm{SL}_2(3)$, và câu trả lời là không.
:::

::: example ex:schz-complements (Các phần bù của $V_4$ trong $A_4$)
Chỉ số của $V_4$ trong $A_4$ là 3, nên các phần bù là các nhóm con cấp 3. Có bốn phần bù. Nhóm $H_i$ gồm các hoán vị chẵn giữ cố định điểm $i$. Theo @thm:schz-abelian, nhóm $V_4$ hoán vị bắc cầu chúng bằng phép liên hợp. @fig:schz-complements vẽ các phần bù này. Phần tử $(1\ 2)(3\ 4)$ đổi chỗ $H_1$ với $H_2$ và đổi chỗ $H_3$ với $H_4$.
:::

::: figure fig:schz-complements {fig=a15-schz-complements width=0.9}
Mười hai phần tử của $A_4$ trong một bảng. Mỗi cột là một lớp kề của $V_4$. Mỗi ký hiệu trong bốn ký hiệu đánh dấu các phần tử của một phần bù $H_i$ nằm ngoài cột thứ nhất. Cả bốn phần bù có chung phần tử đơn vị. Các mũi tên cho thấy phép liên hợp bởi $(1\ 2)(3\ 4)$ dịch chuyển cột giữa như thế nào.
:::

::: check chk:schz-abelian
1. Trong @ex:schz-averaging, tìm phần bù ứng với cách chọn $x$, $2x$, $4x + 3$.
2. Cho $N = \{0, 2\}$ trong $G = \mathbb{Z}/4$. Chứng minh sự tồn tại trong @thm:schz-abelian dừng lại ở đâu?
3. Cho $G = \mathbb{Z}/2 \times \mathbb{Z}/2$ và $N = \mathbb{Z}/2 \times 0$. $N$ có bao nhiêu phần bù, và chúng chia thành bao nhiêu lớp liên hợp?
:::
