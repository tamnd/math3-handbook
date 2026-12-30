---
title: Đường xoắn ốc và phép dựng neusis
source: content/F12-history-of-mathematics/04-archimedes-and-apollonius/06-arch-spiral.md
source_hash: "968a7f3e"
translator: agent
reviewed_by: ""
---

On Spirals định nghĩa đường cong của nó bằng hai chuyển động đều [@heath1897, p. 165]. Một đường thẳng quay đều quanh một đầu cố định. Cùng lúc đó, một điểm chuyển động đều dọc theo đường thẳng, từ đầu cố định, và “điểm sẽ vạch nên một đường xoắn ốc”. Trong tọa độ cực, đây là [[archimedean-spiral|đường xoắn ốc Archimedes]] $r = a\theta$ với $a > 0$. Hai chuyển động đều làm cho bán kính tỉ lệ với góc, và vì vậy đường xoắn ốc chia được các góc.

## Chia một góc bằng đường xoắn ốc

::: proposition prop:arch-spiral-trisect (Đường xoắn ốc chia ba một góc) {lean="none: the statement is about a drawn curve used as a tool, and its content is that r = a theta is strictly increasing"}
Cho vòng thứ nhất của đường xoắn ốc $r = a\theta$, $0 \le \theta \le 2\pi$, đã được vẽ. Gọi $\theta_0$ là một góc với $0 < \theta_0 < 2\pi$, đo từ đường thẳng ban đầu, và cho cạnh của nó cắt vòng thứ nhất tại $Q$. Khi đó đường tròn tâm $O$ với bán kính $OQ/3$ cắt vòng thứ nhất tại một điểm $R$, và tia $OR$ tạo với đường thẳng ban đầu góc $\theta_0/3$.
:::

::: proof
Trên vòng thứ nhất, bán kính $r = a\theta$ tăng ngặt theo $\theta$. Vậy đường tròn bán kính $\rho$ với $0 < \rho < 2\pi a$ cắt vòng thứ nhất tại một điểm, điểm có $\theta = \rho/a$. Ở đây $OQ = a\theta_0$ và $\rho = a\theta_0/3$, nên $\theta = \theta_0/3$.
:::

Một phần ba của đoạn thẳng $OQ$ được tìm ra bằng thước kẻ và compa, nhờ các đường thẳng song song. Vậy thước kẻ, compa và đường xoắn ốc đã vẽ cùng nhau chia ba được mọi góc. Chúng tôi không khẳng định rằng Archimedes đã dùng đường xoắn ốc theo cách này; tính chất đó suy ra từ định nghĩa của ông.

@fig:arch-spiral cho thấy ví dụ dưới đây.

::: figure fig:arch-spiral {fig=f12-arch-spiral width=0.6}
Nửa vòng đầu tiên của một đường xoắn ốc. Tia $OQ$ tạo góc $90^\circ$ với đường thẳng ban đầu. Đường tròn bán kính $OQ/3$ cắt đường xoắn ốc tại $R$, và $OR$ tạo góc $30^\circ$.
:::

::: example ex:arch-spiral-90 (Chia ba một góc vuông)
Lấy $a = 1/\pi$, sao cho nửa vòng đạt tới $r = 1$. Cạnh ở góc $90^\circ$ cắt đường xoắn ốc tại $Q$ với $OQ = \frac1\pi \cdot \frac\pi2 = \frac12$. Đường tròn bán kính $\frac16$ cắt đường xoắn ốc ở chỗ $\theta/\pi = \frac16$, nghĩa là tại $\theta = \pi/6$, tức là $30^\circ$.
:::

## Phép dựng neusis của Book of Lemmas

Heath mô tả một loại phép dựng mà người Hy Lạp dùng bên cạnh thước kẻ và compa [@heath1896, p. lxvii]. Một đường thẳng “được đặt cắt ngang hai đường thẳng hoặc hai đường cong cho trước sao cho nó đi qua một điểm cho trước”, và phần nằm giữa hai đường thẳng hoặc hai đường cong đó có một độ dài cho trước. Đây là một **phép dựng neusis**. Một cây thước có hai vạch làm được việc này: giữ thước tựa vào điểm cho trước, rồi trượt và xoay nó cho tới khi hai vạch nằm trên hai đường cong.

Mệnh đề 8 của Book of Lemmas phát biểu một tính chất của một hình mà một phép dựng như thế cho ra [@heath1897, pp. 309-310]. Heath nói rằng nó “có liên quan tới bài toán chia ba một góc” (p. xxxiii). Như @sec:arch-texts đã nói, Book of Lemmas không thể là của Archimedes ở dạng hiện nay của nó. @fig:arch-neusis cho thấy hình vẽ.

::: figure fig:arch-neusis {fig=f12-arch-neusis width=0.6}
Hình vẽ của Book of Lemmas, Mệnh đề 8. Dây cung $AB$ được kéo dài tới $C$ với $BC$ bằng bán kính. Khi đó góc $AOE$ bằng ba lần góc $BCO$.
:::

::: proposition prop:arch-neusis-trisect (Book of Lemmas, Mệnh đề 8) {lean="none: the proof is a chain of angle facts about isosceles triangles, and the neusis that the trisection needs is not a construction in Euclid's sense"}
Cho $O$ là tâm của một đường tròn bán kính $r$, và cho $A$ và $B$ là các điểm của đường tròn. Cho đường thẳng $AB$ cắt đường thẳng chứa một đường kính $DE$ tại một điểm $C$ trên phần kéo dài của $AB$ về phía $B$, với $O$ nằm giữa $C$ và $E$. Nếu $BC = r$, thì $\angle AOE = 3\,\angle BCO$.
:::

::: proof
Đặt $x = \angle BCO$. Tam giác $BCO$ có $BC = BO = r$, nên $\angle BOC = x$. Góc $OBA$ là một góc ngoài của tam giác này, nên $\angle OBA = 2x$. Tam giác $OAB$ có $OA = OB$, nên $\angle OAB = 2x$. Bây giờ $\angle AOE$ là góc ngoài tại $O$ của tam giác $AOC$, vì $C$, $O$ và $E$ nằm trên một đường thẳng. Vậy $\angle AOE = \angle OAC + \angle OCA = 2x + x = 3x$.
:::

Để chia ba một góc $AOE$ cho trước, vẽ đường tròn tâm $O$ qua $A$ và vẽ đường kính qua $E$. Sau đó đặt một đường thẳng qua $A$ sao cho phần $BC$ nằm giữa đường tròn và đường thẳng $DE$ bằng bán kính. Đây là một phép dựng neusis. Khi đó góc tại $C$ bằng một phần ba của $AOE$. Một đường thẳng với $B$ nằm giữa $A$ và $C$ tồn tại nếu $\angle AOE < 135^\circ$, và khi đó $OC = 2r\cos x$ (xem các bài tập). Với một góc lớn hơn, chia ba một nửa của nó rồi nhân đôi kết quả.

## Cả hai đều không phải là phép dựng bằng thước kẻ và compa

A5 chứng minh rằng không phép dựng nào bằng thước kẻ và compa chia ba được góc $60^\circ$ (@thm:rcc-trisection). Thước kẻ và compa chỉ dựng được các [[constructible-number|số dựng được]], và $\cos 20^\circ$ không phải là một số như thế. Vậy cả hai công cụ ở trên đều vượt ra ngoài thước kẻ và compa. Thước có vạch là một công cụ mới. Đường xoắn ốc là một đường cong mới, và thước kẻ và compa chỉ cho một số điểm của nó, không cho cả đường cong. @sec:arch-tools cho thấy Pappus đã phân loại các bài toán theo các đường cong mà chúng cần như thế nào.

## Phát biểu lại làm mất gì

Phương trình $r = a\theta$ coi góc là một số, độ dài của một cung trên đường tròn đơn vị. Archimedes không có số nào như thế. Đường xoắn ốc của ông nối hai chuyển động, và bán kính so với bán kính như vòng quay so với vòng quay. Phát biểu lại biến việc chia ba thành việc giải $\theta = \rho/a$, và điều này che đi chuyển động.

Chứng minh rằng một công cụ không làm được việc gì đó cũng là hiện đại. A5 cần các trường và bậc của các mở rộng trường để chỉ ra rằng thước kẻ và compa không chia ba được $60^\circ$. Không văn bản Hy Lạp nào trong chương này chứng minh rằng một lời giải phẳng là không thể có. Chúng đưa ra các lời giải bằng những công cụ khác.

::: check chk:arch-spiral

1. Với $a = 1/\pi$, đường tròn bán kính $\frac13$ cắt vòng thứ nhất của đường xoắn ốc ở đâu, và điều đó cho góc nào?
2. Trong @prop:arch-neusis-trisect, lấy $\angle AOE = 90^\circ$. Tìm $\angle BCO$ và $OC$ theo $r$.
3. Vì sao việc lấy một phần ba của đoạn thẳng $OQ$ không cần công cụ mới?
:::
