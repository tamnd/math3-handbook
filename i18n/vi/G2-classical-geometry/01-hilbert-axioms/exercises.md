---
title: Bài tập
source: content/G2-classical-geometry/01-hilbert-axioms/exercises.md
source_hash: "f1f78a3a"
translator: agent
reviewed_by: ""
---

::: exercise exr:hax-four-point {level=1}
Chứng tỏ rằng mô hình bốn điểm của @ex:hax-small-models là một mặt phẳng afin. Chia sáu đường thẳng của nó thành các lớp đường thẳng song song.
:::

::: exercise exr:hax-two-lines {level=1}
Chứng minh từ I1 rằng hai đường thẳng phân biệt của một hình học liên thuộc có nhiều nhất một điểm chung.
:::

::: exercise exr:hax-point-two-lines {level=1}
Chứng minh rằng trong một hình học liên thuộc, mỗi điểm nằm trên ít nhất hai đường thẳng.
:::

::: exercise exr:hax-f3-plane {level=1}
Trong mặt phẳng afin trên $\mathbb{F}_3$, hãy liệt kê bốn đường thẳng đi qua $(0, 0)$ cùng các điểm của chúng. Tìm đường thẳng đi qua $(1, 1)$ và $(2, 0)$.
:::

::: exercise exr:hax-seven-points {level=2}
Một hình học liên thuộc có hai tính chất sau: mỗi đường thẳng có đúng ba điểm, và hai đường thẳng bất kỳ đều gặp nhau. Chứng minh rằng nó có đúng bảy điểm và bảy đường thẳng.
:::

::: exercise exr:hax-isosceles-converse {level=2}
Trong một mặt phẳng Hilbert, cho $ABC$ là một tam giác có các góc tại $B$ và $C$ bằng nhau. Chứng minh rằng $AB \cong AC$. Dùng g.c.g cho các tam giác $ABC$ và $ACB$.
:::

::: exercise exr:hax-summit-angles {level=2}
Chứng minh rằng các góc trên của một tứ giác Saccheri $ABCD$ bằng nhau. Dùng c.g.c cho các tam giác $DAB$ và $CBA$, rồi dùng c.c.c.
:::

::: exercise exr:hax-taxicab-circle {level=2}
1. Vẽ tập các điểm $P$ với $d_T(O, P) = 1$, cho $O = (0, 0)$. Chứng tỏ rằng nó là một hình vuông, và tìm các đỉnh của nó.
2. Tìm hai đường tròn taxi như vậy có bán kính $1$, với các tâm khác nhau, có vô hạn điểm chung.
:::

::: exercise exr:hax-n-squared {level=2}
Chứng minh phần 3 của @prop:hax-finite-affine-counts: một mặt phẳng afin cấp $n$ có $n^2$ điểm. Hãy đếm các điểm trên các đường thẳng đi qua một điểm.
:::

::: exercise exr:hax-crossbar-proof {level=3}
Chứng minh @thm:hax-crossbar. Lấy một điểm $E$ với $A$ nằm giữa $C$ và $E$, và áp dụng tiên đề Pasch cho tam giác $EBC$ và đường thẳng $AD$.
:::

::: exercise exr:hax-summit-obtuse {level=3}
Trong một mặt phẳng Hilbert có một số đo độ, chứng minh rằng các góc trên của một tứ giác Saccheri không phải là góc tù. Giả sử rằng đường chéo $AC$ nằm trong miền trong của các góc tại $A$ và $C$.
:::

::: exercise exr:hax-rectangle {level=3}
Làm việc trong một mặt phẳng Hilbert có một số đo độ.

1. Giả sử mỗi tam giác có tổng các góc $180$. Chứng minh rằng mỗi tứ giác Saccheri là một hình chữ nhật.
2. Giả sử có một hình chữ nhật. Chứng minh rằng mỗi tam giác có tổng các góc $180$. Dùng @thm:hax-saccheri-legendre và sự kiện được dẫn ra trước @thm:hax-parallel-equivalents.
:::

::: exercise exr:hax-pasch-independent {level=3}
Bài tập này cho thấy tiên đề Pasch không suy ra từ I1 đến I3 và B1 đến B3. Lấy các điểm và các đường thẳng của $\mathbb{R}^2$. Trên đường thẳng $m$ gồm các điểm $P(s) = (s, 1 - s)$, cho $P(s)$ nằm giữa $P(r)$ và $P(u)$ khi $\varphi(s)$ nằm ngặt giữa $\varphi(r)$ và $\varphi(u)$, trong đó $\varphi$ đổi chỗ $1$ và $3$ và giữ nguyên mọi số thực khác. Trên mỗi đường thẳng khác, giữ quan hệ nằm giữa thông thường.

1. Chứng tỏ rằng I1 đến I3 và B1 đến B3 đúng.
2. Cho $A = (0, 1)$, $B = (0, -1)$, $C = (2, -1)$, và cho $\ell$ là trục $x$. Chứng tỏ rằng $\ell$ gặp đoạn thẳng $AB$ và không gặp $AC$ lẫn $BC$.
:::

::: exercise exr:hax-separation-collinear {level=3}
Hoàn thành chứng minh của @thm:hax-plane-separation. Cho $A$, $B$, $C$ là các điểm phân biệt của một đường thẳng $m$, không điểm nào nằm trên $\ell$, sao cho $\ell$ gặp các đoạn thẳng $AB$ và $BC$. Chứng minh rằng $\ell$ không gặp đoạn thẳng $AC$. Dùng một điểm $E$ nằm ngoài $m$, như trong chứng minh tính bắc cầu.
:::

::: exercise exr:hax-affine-search {level=3 compute=true}
Viết một chương trình tìm mọi mặt phẳng afin cấp $3$ trên các điểm $0, 1, \dots, 8$, và xác định có bao nhiêu mặt phẳng như vậy sai khác một đẳng cấu. Sau đó làm tương tự cho cấp $4$. Dùng các số đếm của @prop:hax-finite-affine-counts để thu hẹp việc tìm kiếm, và cố định càng nhiều đường thẳng càng tốt trước khi bắt đầu.
:::

::: exercise exr:hax-pasch-interior {level=4 source=pasch1882}
Trong một mặt phẳng Hilbert, cho $D$ là một điểm nằm trong miền trong của mỗi góc của tam giác $ABC$. Chứng minh rằng mỗi đường thẳng đi qua $D$ không đi qua đỉnh nào sẽ gặp đúng hai cạnh của tam giác.
:::

::: exercise exr:hax-saccheri-acute {level=4 source=saccheri1733}
Trong một mặt phẳng Hilbert, cho $ABCD$ là một tứ giác Saccheri có các góc trên nhọn. Chứng minh rằng cạnh trên $CD$ dài hơn đáy $AB$, nghĩa là $AB$ bằng một phần của $CD$. Dùng các trung điểm $M$ của $AB$ và $N$ của $CD$, và trước hết chứng tỏ rằng đường thẳng $MN$ vuông góc với cả hai.
:::

::: exercise exr:hax-non-archimedean {level=4 source=hilbert1902}
Hilbert đã dựng một trường được sắp $\Omega(t)$ gồm các hàm của $t$, trong đó $t$ lớn hơn mỗi số tự nhiên và $\sqrt{1 + \omega^2}$ tồn tại với mỗi $\omega$. Mặt phẳng $\Omega(t)^2$, với các định nghĩa của @thm:hax-cartesian-model, là một mặt phẳng Hilbert [@hilbert1902, Section 12].

1. Chứng tỏ rằng tiên đề Archimedes không đúng với các đoạn thẳng từ $(0, 0)$ đến $(1, 0)$ và từ $(0, 0)$ đến $(t, 0)$.
2. Cho $\alpha$ là góc tại $(0, 0)$ giữa các tia đi qua $(1, 0)$ và $(t, 1)$, có tang $u = 1/t$. Thừa nhận rằng một góc có tang $s$ và góc $\alpha$ đặt kề bên nó cho một góc có tang $(s + u)/(1 - su)$. Chứng tỏ rằng $k$ bản sao của $\alpha$ đặt cạnh nhau cho một góc có tang nhiều nhất là $2k/t$, với mỗi $k$.
3. Suy ra rằng mặt phẳng này không có số đo độ nào.
:::

## Cùng trao đổi

- Hilbert lấy c.g.c làm một tiên đề, trong khi Euclid chứng minh nó bằng cách dời một tam giác. Một tiên đề về việc dời các hình sẽ phải nói gì? Hãy so sánh câu trả lời của bạn với các phép đẳng cự của Chương 2.
- Không ai nghi ngờ tiên đề Pasch trước năm 1882, vậy mà nó lại vắng mặt trong danh sách của Euclid. Vì sao một phát biểu mà ai cũng dùng lại có thể vắng mặt trong một danh sách tiên đề?
- Dự án: liệt kê mọi song ánh của bảy điểm của mặt phẳng Fano biến các đường thẳng thành các đường thẳng, bằng tay theo một thứ tự khéo léo hoặc bằng một chương trình. Có bao nhiêu song ánh như vậy, và bao nhiêu trong số đó giữ nguyên một điểm cho trước?
