---
title: "Cái sàng cho các cấp"
source: content/A15-finite-group-theory/04-transfer/07-tnsf-sieve.md
source_hash: "ce44baf2"
translator: agent
reviewed_by: ""
---

Những số nào không quá 1000 có thể là cấp của một nhóm đơn không abel? A3 đã trả lời đến 60 bằng các định lý Sylow (@prop:syl-not-simple). Bây giờ ta có các phép thử mạnh hơn. Mỗi phép thử chỉ cần con số, chứ không cần nhóm. Vậy ta có thể viết các phép thử thành một chương trình và xem chúng đi được bao xa.

## Các phép thử

Cho $G$ là một nhóm đơn không abel cấp $n$. Với một ước nguyên tố $p$ của $n$, gọi $p^e$ là lũy thừa lớn nhất của $p$ trong $n$, và gọi $n_p$ là số các $p$-nhóm con Sylow. Một *ứng viên* cho $p$ là một ước $d$ của $n/p^e$ sao cho $d$ đồng dư với 1 modulo $p$. Theo @thm:syl-third, $n_p$ là một ứng viên, và $n_p \ne 1$ vì $G$ là nhóm đơn.

Còn một điều kiện nữa. Nhóm $G$ có $d = n_p$ nhóm con Sylow ứng với $p$, và nó tác động lên chúng bằng phép liên hợp. Tác động này bắc cầu và $G$ là nhóm đơn, nên đồng cấu $G \to S_d$ là đơn ánh. Ảnh của nó nằm trong $A_d$, vì $G$ không có nhóm con nào chỉ số 2. Do đó $n$ là ước của $d!/2$. Điều tương tự đúng với mọi nhóm con chỉ số $d > 1$ trong $G$.

::: algorithm alg:tnsf-sieve (Cái sàng cho các cấp của các nhóm đơn) {lean="none: được kiểm tra bằng các phép kiểm thử Go"}
Đầu vào: một số nguyên $n > 1$. Đầu ra: "bị loại" cùng với số thứ tự của một phép thử, hoặc "còn lại". Nếu $n$ bị loại, thì không có nhóm đơn không abel nào cấp $n$.

1. *Lũy thừa nguyên tố.* Nếu $n$ là một lũy thừa của một số nguyên tố, loại nó.
2. *Sylow.* Nếu với một số nguyên tố $p$ nào đó, số 1 là ứng viên duy nhất, loại $n$.
3. *Chỉ số.* Với mỗi $p$, chỉ giữ lại các ứng viên $d > 1$ sao cho $n$ là ước của $d!/2$. Nếu với một $p$ nào đó không còn ứng viên nào, loại $n$.
4. *Chuyển.* Với mỗi $p$ có $e = 1$, tính các ước chung lớn nhất của $n/(dp)$ và $p - 1$, cho mọi ứng viên $d$ còn lại. Với mỗi $p$ có $e = 2$, làm như vậy với $n/(dp^2)$ và $(p-1)(p^2-1)$. Nếu với một $p$ nào đó tất cả các ước chung này đều bằng 1, loại $n$.
5. *Hai số nguyên tố.* Nếu $n$ chỉ có hai ước nguyên tố, loại nó.
6. Trong các trường hợp khác, $n$ còn lại.
:::

Vì sao mỗi bước là đúng? Một nhóm có cấp là lũy thừa nguyên tố có tâm không tầm thường, nên bước 1 đúng. Ta đã thấy bước 2 và bước 3, còn bước 5 là định lý Burnside về hai số nguyên tố, @thm:bpq-burnside. Trong bước 4, cho $P$ là một $p$-nhóm con Sylow cấp $p$ hoặc $p^2$. Nó là abel, nên $P \le C_G(P)$. Chỉ số $|N_G(P) : C_G(P)|$ là ước của $|N_G(P) : P| = n/(dp^e)$, và nó nguyên tố cùng nhau với $p$. Nó cũng là ước của $|\operatorname{Aut}(P)|$, tức là của $p - 1$, $p(p-1)$ hoặc $p(p-1)(p^2-1)$. Nếu ước chung lớn nhất bằng 1 với mỗi $d$, thì $N_G(P) = C_G(P)$. Theo @thm:tnsf-burnside, $G$ có một $p$-phần bù chuẩn tắc, và nó không phải là nhóm đơn.

## Những gì cái sàng để lại

Chương trình của chương này cho kết quả sau với 999 số từ 2 đến 1000, xem cả @fig:tnsf-sieve. Mỗi số được đếm ở phép thử đầu tiên loại nó.

| Phép thử | Số các số bị loại | Các ví dụ đầu tiên |
| --- | --- | --- |
| Lũy thừa nguyên tố | 193 | 2, 3, 4, 5, 7 |
| Sylow | 714 | 6, 10, 14, 15, 18 |
| Chỉ số | 33 | 12, 24, 36, 48, 72 |
| Chuyển | 33 | 30, 56, 90, 105, 132 |
| Hai số nguyên tố | 5 | 288, 432, 576, 800, 864 |
| Còn lại | 21 | 60, 120, 168, 180, 264 |

21 số còn lại là
$$
\begin{gathered} \mathbf{60},\ 120,\ \mathbf{168},\ 180,\ 264,\ 336,\ \mathbf{360},\ 420,\ 480,\ \mathbf{504},\ 528, \\ 560,\ 612,\ \mathbf{660},\ 672,\ 720,\ 756,\ 760,\ 792,\ 840,\ 960 . \end{gathered}
$$ {#eq:tnsf-survivors}
Với năm số in đậm, có một nhóm đơn: $A_5$, $\mathrm{PSL}_2(7)$, $A_6$, $\mathrm{PSL}_2(8)$ và $\mathrm{PSL}_2(11)$. Chương 8 chứng minh rằng các nhóm $\mathrm{PSL}_2(q)$ trong danh sách này là nhóm đơn. 16 số kia không phải là cấp của các nhóm đơn, nhưng mỗi số cần một lập luận về nhóm. Ta xét số 120 ở dưới, còn 264, 420 và 756 là các bài tập. Kết quả đầy đủ đến 660 là của Hölder và Cole [@holder1892; @cole1892; @cole1893]. Burnside đi tiếp từ 660 đến 1092 và không tìm thấy thêm cấp nào ở giữa [@burnside1895].

::: figure fig:tnsf-sieve {fig=a15-tnsf-sieve width=1.0}
Các số từ 1 đến 1000 trong hai mươi hàng, mỗi hàng năm mươi số, hàng thứ nhất ở trên cùng. Các ô trống: các lũy thừa nguyên tố và số 1. Các ô nhạt: bị phép thử Sylow loại. Các dấu ứng với phép thử chỉ số, phép thử chuyển, phép thử hai số nguyên tố và 21 số còn lại.
:::

Gần như mọi số đều bị hai phép thử đầu tiên loại, và ta thấy trong @fig:tnsf-sieve rằng phần còn lại là các số có nhiều ước. Một số có nhiều ước thì có nhiều ứng viên. Đó là lý do vì sao 60, 120, 180, 360, 420, 720 và 840 là khó.

::: example ex:tnsf-order-1092 (Một cấp còn lại vì có lý do)
Với $n = 1092 = 4 \cdot 3 \cdot 7 \cdot 13$, ứng viên duy nhất cho $p = 13$ là $d = 14$, và cho $p = 7$ là $d = 78$. Với $p = 13$, ta được $n/(14 \cdot 13) = 6$. Ước chung lớn nhất của 6 và 12 là 6, và phép thử chuyển không cho biết gì. Với $p = 7$, ta được $n/(78 \cdot 7) = 2$, và ước chung lớn nhất của 2 và 6 là 2. Với $p = 3$, có năm ứng viên sau phép thử chỉ số, và với $d = 13$ ta được 28, với ước chung lớn nhất là 2. Với $p = 2$ và $d = 13$, ta so sánh 21 với $1 \cdot 3$ và được 3. Vậy 1092 vượt qua mọi phép thử. Nó phải vượt qua, vì $\mathrm{PSL}_2(13)$ là một nhóm đơn có cấp này. Trong nhóm đó, một 13-nhóm con Sylow có 14 liên hợp, với chuẩn hóa tử cấp 78.
:::

## Các nhóm đơn cấp nhỏ

Còn lại những gì giữa 60 và 168? Một số trong danh sách là 60, và với số này ta muốn biết đó là nhóm nào. Công cụ là một phát biểu về các nhóm thay phiên.

::: lemma lem:tnsf-index-six (Các nhóm con chỉ số n trong nhóm thay phiên) {lean="none: không có trong Mathlib dưới dạng này"}
Cho $n \ge 5$, và cho $H$ là một nhóm con chỉ số $n$ trong $A_n$. Khi đó $H \cong A_{n-1}$.
:::

::: proof
Cho $A_n$ tác động lên $n$ lớp kề của $H$. Theo @thm:alt-an-simple, nhóm $A_n$ là nhóm đơn, nên đồng cấu $\rho : A_n \to S_n$ là đơn ánh. Ảnh của nó có chỉ số 2 trong $S_n$, nên ảnh ấy chuẩn tắc, và theo @cor:alt-normal-sn ảnh ấy là $A_n$. Nhóm con $H$ là nhóm con ổn định của lớp kề $H$. Vậy $\rho(H)$ là nhóm con ổn định của một điểm trong $A_n$, và đây là một bản sao của $A_{n-1}$.
:::

::: theorem thm:tnsf-below-168 (Các nhóm đơn có cấp dưới 168) {lean="none: không có trong Mathlib"}
Cho $G$ là một nhóm đơn không abel có cấp nhỏ hơn 168. Khi đó $G \cong A_5$.
:::

::: proof
Theo @prop:syl-not-simple, ta có $|G| \ge 60$. Từ 60 đến 167, hai phép thử đầu tiên của @alg:tnsf-sieve để lại mười ba số. Với mười một số trong đó, bảng cho một số nguyên tố $p$ và các ứng viên $d > 1$ cho số nguyên tố này.

| $n$ | $p$ | $d$ | Lý do |
| --- | --- | --- | --- |
| 72, 108 | 3 | 4 | $4!/2 = 12$ |
| 96 | 2 | 3 | $3!/2 = 3$ |
| 80, 160 | 2 | 5 | $5!/2 = 60$ |
| 112 | 2 | 7 | $7!/2 = 2520$ không là một bội của 16 |
| 150 | 5 | 6 | $6!/2 = 360$ |
| 90 | 5 | 6 | $\lvert N_G(P) \rvert = 15$, và 3 nguyên tố cùng nhau với 4 |
| 105 | 7 | 15 | $N_G(P) = P$ |
| 132 | 11 | 12 | $N_G(P) = P$ |
| 144 | 3 | 4, 16 | $4!/2 = 12$, và $N_G(P) = P$ với $d = 16$ |

Trong năm hàng đầu, $n$ không là ước của $d!/2$. Trong các hàng khác, với $d$ cuối cùng, nhóm con Sylow $P$ có cấp $p$ hoặc $p^2$ và nằm trong tâm của chuẩn hóa tử của nó. Vậy @thm:tnsf-burnside cho một $p$-phần bù chuẩn tắc. Còn lại hai số.

*Cấp 120.* Ứng viên duy nhất cho $p = 5$ là 6. Vậy $G$ sẽ đẳng cấu với một nhóm con của $A_6$, có chỉ số $360/120 = 3$. Nhưng $A_6$ là nhóm đơn, và theo @prop:act-coset-action, một nhóm con chỉ số 3 sẽ cho một đồng cấu đơn ánh $A_6 \to S_3$. Điều này không thể xảy ra.

*Cấp 60.* Ở đây cũng có sáu 5-nhóm con Sylow. Vậy $G$ đẳng cấu với một nhóm con của $A_6$, lần này có chỉ số $360/60 = 6$. Theo @lem:tnsf-index-six, $G \cong A_5$.
:::

Số 168 là số đầu tiên mà loại lập luận này không dẫn đến một nhóm quen thuộc. Có một nhóm đơn cấp 168, và Chương 8 chứng minh rằng nó là duy nhất, sai khác một đẳng cấu.

::: check chk:tnsf-sieve
1. Áp dụng @alg:tnsf-sieve cho $n = 495$ và cho $n = 1001$. Phép thử nào loại chúng?
2. Số 56 bị phép thử chuyển loại. Số nguyên tố nào làm được điều đó?
3. Vì sao phép thử chỉ số dùng $d!/2$ chứ không dùng $d!$? Tìm một $n$ trong các số của chứng minh @thm:tnsf-below-168 sao cho với $n$ ấy, $d!$ là không đủ.
:::
