---
title: "Bài tập"
source: content/T4-elliptic-curves/11-congruent-numbers/exercises.md
source_hash: "9bd2e7c8"
translator: agent
reviewed_by: ""
---

::: exercise exr:cnum-area-six {level=1}
Điểm $(12, 36)$ nằm trên $E_6 : y^2 = x^3 - 36x$. Hãy tìm bộ ba của nó theo @eq:cnum-to-triangle, và kiểm tra rằng đó là một tam giác có diện tích 6. Sau đó hãy gửi bộ ba trở lại theo @eq:cnum-to-point.
:::

::: exercise exr:cnum-four {level=1}
4 có là một số đồng dư không? Hãy trả lời theo hai cách: bằng cách co giãn một tam giác, và bằng một đẳng cấu giữa $E_4$ và $E_1$.
:::

::: exercise exr:cnum-tunnell-one {level=1}
Hãy tính bằng tay các số đếm của Tunnell $A(1)$ và $B(1)$, cùng $C(1)$ và $D(1)$. Chúng cho biết gì về các số 1 và 2?
:::

::: exercise exr:cnum-lean {level=1 lean=true}
Hãy chứng minh trong Lean rằng $(-3, 9)$ nằm trên $y^2 = x^3 - 36x$. Trước hết hãy chứng minh đẳng thức $9^2 = (-3)^3 - 36 \cdot (-3)$ trong $\mathbb{Q}$ bằng `norm_num`. Sau đó hãy định nghĩa `E6 : WeierstrassCurve ℚ := ⟨0, 0, 0, -36, 0⟩` và chứng minh `E6.toAffine.Equation (-3) 9`, dùng `WeierstrassCurve.Affine.equation_iff` và `norm_num`.
:::

::: exercise exr:cnum-thirty-four {level=1}
Hãy kiểm tra rằng $(-2, 48)$ nằm trên $E_{34}$. Hãy tìm tam giác có diện tích 34 mà điểm đó cho, và kiểm tra diện tích cùng cạnh huyền của nó.
:::

::: exercise exr:cnum-area-seven {level=2}
Điểm $(25, 120)$ nằm trên $E_7$. Hãy tìm tam giác của nó, và so sánh với @fig:cnum-opening. Sau đó hãy tìm điểm của bộ ba $(35/12, 24/5, 337/60)$, với các cạnh góc vuông theo đúng thứ tự này, và so sánh nó với đầu ra của @alg:cnum-search trong @sec:cnum-torsion.
:::

::: exercise exr:cnum-counts-five-eleven {level=2}
Hãy tính bằng tay $A(5)$, $B(5)$, $A(11)$ và $B(11)$, liệt kê các nghiệm. Hãy xác định @thm:cnum-tunnell nói gì về 5 và 11.
:::

::: exercise exr:cnum-progression {level=2}
Hãy chứng minh rằng $n$ là một số đồng dư khi và chỉ khi có một số hữu tỉ $r$ sao cho $r^2 - n$, $r^2$ và $r^2 + n$ đều là bình phương của các số hữu tỉ. Hãy dùng điều đó để tìm ba số chính phương với công sai 6 và ba số chính phương với công sai 7.
:::

::: exercise exr:cnum-torsion-five {level=2}
(a) Hãy liệt kê các điểm của $\tilde{E}_5(\mathbb{F}_3)$, và suy ra $E_5(\mathbb{Q})_{\mathrm{tors}}$ từ @thm:tors-reduction-injective mà không dùng định lý Dirichlet. (b) Hãy suy ra rằng $P = (-4, 6)$ có cấp vô hạn. (c) Hãy tính $2P$ và tam giác của nó, và kiểm tra rằng diện tích bằng 5.
:::

::: exercise exr:cnum-twist-five {level=2}
Hãy đếm số điểm của $E_n$ trên $\mathbb{F}_5$ với $n = 1, 2, 3, 4$ bằng cách liệt kê chúng. Hãy so sánh với @eq:cnum-twist-count, dùng $5 = 1^2 + 2^2$.
:::

::: exercise exr:cnum-scaling {level=2}
Cho $k \geq 1$ là một số nguyên. Hãy chứng minh rằng đẳng cấu $(x, y) \mapsto (k^2x, k^3y)$ từ $E_n$ sang $E_{nk^2}$ gửi điểm của một bộ ba $(a, b, c) \in \mathcal{T}_n$ tới điểm của $(ka, kb, kc) \in \mathcal{T}_{nk^2}$. Hãy kiểm tra điều đó trên $(3, 4, 5)$ với $k = 2$.
:::

::: exercise exr:cnum-compute {level=2 compute=true}
(a) Với `Counts` của `examples/T4/congruent`, hãy liệt kê các $n < 1000$ không có ước chính phương mà tiêu chuẩn của @thm:cnum-tunnell không thỏa, và đếm chúng trong từng lớp theo môđun 8. (b) Hãy đối chiếu kết quả với $n \leq 50$ với phép xuống thang 2 của Chương 5: những $n$ nào có hạng Selmer $s = 0$, và số nào không thỏa tiêu chuẩn dù $s > 0$? (c) Với những $n < 1000$ nào có $n \equiv 1, 2, 3 \pmod 8$ thì tiêu chuẩn được thỏa?
:::

::: exercise exr:cnum-triangles-points-proof {level=3}
Bài tập này đưa ra một chứng minh thứ hai của @thm:cnum-triangles-points qua các điểm hữu tỉ của đường tròn (@prop:dio-rational-circle). Cho $(a, b, c) \in \mathcal{T}_n$ và đặt $t = (c - a)/b$. (a) Hãy chứng minh rằng $a/c = (1 - t^2)/(1 + t^2)$ và $b/c = 2t/(1 + t^2)$, tức điểm của đường tròn ứng với tham số $t$. (b) Hãy viết $ab = 2n$ theo $t$ và $c$, và suy ra rằng $x = n/t$ và $y = n^2(1 + t^2)/(t^2c)$ thỏa mãn $y^2 = x^3 - n^2x$. (c) Hãy chứng minh rằng đây là điểm của @eq:cnum-to-point. (d) Hãy đảo ngược các bước để tìm ánh xạ ngược.
:::

::: exercise exr:cnum-torsion-proof {level=3}
Bài tập này đưa ra một chứng minh thứ hai của @thm:cnum-torsion qua định lý Mazur (@thm:tors-mazur). (a) Hãy chứng minh rằng nếu $E_n(\mathbb{Q})_{\mathrm{tors}}$ có cấp lớn hơn 4, thì $E_n$ có một điểm hữu tỉ cấp 3 hoặc cấp 4. (b) Hãy chứng minh rằng một điểm $P$ với $2P = (n, 0)$ có $x^2 - 2nx - n^2 = 0$, và rằng $2P = (0, 0)$ và $2P = (-n, 0)$ là không thể. (c) Hãy dùng đa thức chia @eq:tors-psi3 để chứng minh rằng không có số hữu tỉ $x$ nào là hoành độ $x$ của một điểm cấp 3. (d) Hãy kết luận.
:::

::: exercise exr:cnum-twist-count-proof {level=3}
Bài tập này đưa ra một chứng minh thứ hai của @prop:cnum-twist-count không dùng tổng đặc trưng. Cho $p$ là một số nguyên tố lẻ với $p \nmid n$, và $f(x) = x^3 - x$. (a) Nếu $n \equiv m^2 \pmod p$, hãy chứng minh rằng $E_n$ và $E_1$ đẳng cấu trên $\mathbb{F}_p$. (b) Nếu $n$ không phải là số chính phương theo môđun $p$, hãy chứng minh rằng với mỗi $x \in \mathbb{F}_p$, các phương trình $y^2 = f(x)$ và $ny^2 = f(x)$ có tổng cộng 2 nghiệm. (c) Hãy suy ra $\#E_1(\mathbb{F}_p) + \#E_n(\mathbb{F}_p) = 2p + 2$ trong trường hợp (b), và kết luận.
:::

::: exercise exr:cnum-congruent-rank-proof {level=3}
(a) Hãy dùng @thm:cnum-torsion để đưa ra một chứng minh thứ hai rằng một số đồng dư $n$ cho một đường cong $E_n$ có hạng dương. (b) Chứng minh của @thm:cnum-congruent-rank trong @sec:cnum-curve đã giả sử $n$ không có ước chính phương. Hãy tìm bước không đúng với $n = 24$ và tam giác $(6, 8, 10)$, và giải thích vì sao việc quy về $n$ không có ước chính phương sửa được bước đó.
:::

::: exercise exr:cnum-fermat1670 {level=4 source=fermat1670}
Ghi chú của Fermat về Diophantus VI.26 chứng minh rằng diện tích của một tam giác vuông có các cạnh nguyên không bao giờ là một số chính phương [@fermat1670]. (a) Hãy chứng minh rằng một nghiệm của $X^4 - Y^4 = Z^2$ trong các số nguyên khác không cho điểm $(X^2/Y^2, XZ/Y^3)$ của $E_1$. (b) Hãy chứng minh rằng một tam giác có diện tích 1 cho một nghiệm như vậy, qua @eq:cnum-to-point và @thm:cnum-triangles-points. (c) Hãy đọc ghi chú đó, qua một bản dịch nếu cần, và cho biết bước nào trong phép xuống thang của ông khớp với việc chia đôi một điểm của $E_1$ trong Mục 11.2.
:::

::: exercise exr:cnum-tunnell1983 {level=4 source=tunnell1983}
Chứng minh của Tunnell dùng hai dạng modula có trọng số $3/2$ [@tunnell1983]. Một trong hai dạng là tích
$$ g = q \prod_{k \geq 1} (1 - q^{8k})(1 - q^{16k}) \sum_{m \in \mathbb{Z}} q^{2m^2} = \sum_{n \geq 1} g_n q^n . $$
(a) Hãy tính $g_n$ với $n < 40$ lẻ từ tích này, và kiểm tra rằng $A(n) - 2B(n) = -2g_n$. (b) Hãy thay $q^{2m^2}$ bởi $q^{4m^2}$, và tìm hệ thức với $C(n) - 2D(n)$ với $n$ lẻ. (c) Hãy đọc phát biểu của định lý chính của Tunnell, và ghép các phần của nó với các phần của @thm:cnum-tunnell.
:::

## Cùng trao đổi

1. Vì sao ánh xạ của @eq:cnum-to-point cần $c \neq a$, và vì sao điều đó không bao giờ sai với một bộ ba của $\mathcal{T}_n$?
2. @prop:cnum-tunnell-table chứng minh danh sách đến 50 mà không cần giả thuyết nào. Phần nào của chứng minh trở nên khó với một $n$ lớn thỏa tiêu chuẩn, và vì sao?
3. Hãy dạy lại: hãy giải thích, với @fig:cnum-ellipsoid, vì sao các số đếm của Tunnell là hữu hạn và máy tính tìm ra chúng như thế nào.
4. Dự án: hãy tìm một điểm trên $E_{53}$ hoặc $E_{79}$. Phép tìm kiếm của @alg:cnum-search với một cận lớn hơn, hoặc một phép tìm kiếm trên các đường cong $ny^2 = x^3 - x$ viết dưới dạng các đường bậc bốn, là hai cách để bắt đầu.
