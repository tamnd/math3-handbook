---
title: Chia ba góc
source: content/A5-galois-theory/03-ruler-compass/04-rcc-trisect.md
source_hash: "d3ede9e9"
translator: agent
reviewed_by: ""
---

Một góc $\theta$ được cho bởi ba điểm: đỉnh 0, điểm 1 trên một cạnh, và điểm $e^{i\theta}$ trên cạnh kia. Góc là dựng được khi $e^{i\theta}$ là một số dựng được. Vì $e^{i\theta} = \cos\theta + i\sin\theta$ và $\sin\theta = \pm\sqrt{1 - \cos^2\theta}$, điều này xảy ra đúng khi $\cos\theta$ là dựng được (@prop:rcc-coordinates).

## Công thức góc gấp ba

Khai triển $(\cos\theta + i\sin\theta)^3 = \cos 3\theta + i\sin 3\theta$ và lấy phần thực. Với $c = \cos\theta$ và $\sin^2\theta = 1 - c^2$,
$$ \cos 3\theta = c^3 - 3c\sin^2\theta = 4c^3 - 3c . $$ {#eq:rcc-triple}
Vậy chia ba một góc $3\theta$ là giải phương trình bậc ba $4c^3 - 3c = \cos 3\theta$ để tìm $c = \cos\theta$. Với $3\theta = 90^\circ$, phương trình bậc ba là $4c^3 - 3c = 0$, có nghiệm $c = \cos 30^\circ = \sqrt 3/2$. Với $3\theta = 60^\circ$, nó là $4c^3 - 3c = \frac12$.

::: proposition prop:rcc-cos20 (Côsin của 20 độ)
Số $x = 2\cos 20^\circ$ là một nghiệm của $x^3 - 3x - 1$, và đa thức này bất khả quy trên $\mathbb{Q}$. Vậy $\cos 20^\circ$ có bậc 3 trên $\mathbb{Q}$.
:::

::: proof
Đặt $\theta = 20^\circ$ vào @eq:rcc-triple: $4c^3 - 3c = \cos 60^\circ = \frac12$. Nhân với 2 và viết $x = 2c$; khi đó $x^3 - 3x - 1 = 0$. Một nghiệm hữu tỉ của đa thức monic này là một số nguyên chia hết 1. Nhưng $1 - 3 - 1 = -3$ và $-1 + 3 - 1 = 1$, nên không có nghiệm nào như vậy, và đa thức bậc ba này bất khả quy theo @thm:irrt-degree-three. Vì $\mathbb{Q}(\cos 20^\circ) = \mathbb{Q}(x)$, cả hai đều có bậc 3.
:::

::: lean prop:rcc-cos20
:::

Ba nghiệm của $x^3 - 3x - 1$ là $2\cos 20^\circ$, $2\cos 140^\circ$ và $2\cos 260^\circ$, vì gấp ba mỗi góc này đều được $60^\circ$, sai khác một bội của $360^\circ$. @fig:rcc-trisect cho thấy góc và đa thức bậc ba.

::: figure fig:rcc-trisect {fig=a5-rcc-trisect width=0.95}
Trái: góc $60^\circ$ tại 0, với điểm $e^{i\pi/3}$ trên đường tròn đơn vị, và một phần ba của nó, $20^\circ$, với $e^{i\pi/9}$. Phải: đồ thị của $x^3 - 3x - 1$ với ba nghiệm thực $2\cos 20^\circ \approx 1.879$, $2\cos 140^\circ \approx -1.532$ và $2\cos 260^\circ \approx -0.347$. Không nghiệm nào là hữu tỉ, nên tất cả đều có bậc 3.
:::

::: theorem thm:rcc-trisection (Không thể chia ba góc 60 độ) {lean="none: chứng minh dựa vào mối liên hệ giữa các bước dựng bằng thước và compa và các mở rộng bậc hai, phần này dài và được để lại cho một lượt sau"}
Góc $60^\circ$ là dựng được, nhưng góc $20^\circ$ thì không. Vậy không có phép dựng nào bằng thước và compa chia ba được mọi góc.
:::

::: proof
Điểm $e^{i\pi/3} = \frac12 + \frac{\sqrt 3}{2}i$ là dựng được; nó là đỉnh thứ ba của tam giác đều dựng trên đoạn thẳng từ 0 tới 1. Nếu góc $20^\circ$ dựng được, thì $\cos 20^\circ$ dựng được, và theo @thm:rcc-wantzel bậc của nó là một lũy thừa của 2. Theo @prop:rcc-cos20, bậc của nó là 3. Một phép dựng chia ba mọi góc sẽ chia ba góc $60^\circ$, góc được cho bởi các điểm dựng được 0, 1 và $e^{i\pi/3}$, và như vậy nó sẽ dựng được $e^{i\pi/9}$ từ 0 và 1.
:::

Điều này chứng minh @thm:cns-impossible (b) của S16.

## Các góc chia ba được

Định lý nói về một phép dựng cho mọi góc. Nhiều góc riêng lẻ chia ba được.

- Góc $90^\circ$: một phần ba của nó, $30^\circ$, là dựng được, với $\cos 30^\circ = \sqrt 3/2$.
- Góc $180^\circ$: một phần ba của nó là $60^\circ$.
- Mọi góc $3\theta$ với $\theta$ dựng được, chẳng hạn $3 \cdot 15^\circ = 45^\circ$ (@ex:rcc-tower-15).

Nếu một góc $\varphi$ được cho, câu hỏi là $\cos(\varphi/3)$ có nằm ở đỉnh của một tháp mở rộng bậc hai của $\mathbb{Q}(\cos\varphi)$ hay không, chứ không phải của $\mathbb{Q}$. Với $\varphi = 60^\circ$, hai trường này trùng nhau. @exr:rcc-trisect-criterion chỉ ra rằng $\varphi$ chia ba được đúng khi $4x^3 - 3x - \cos\varphi$ khả quy trên $\mathbb{Q}(\cos\varphi)$. Với $\cos\varphi$ siêu việt, đa thức bậc ba này bất khả quy trên $\mathbb{Q}(\cos\varphi)$, nên hầu hết các góc không chia ba được.

## Thước có vạch

Với thêm một dụng cụ, mọi góc đều chia ba được. S16 đã đưa ra phép dựng từ Sách các bổ đề được gán cho Archimedes (@rem:cns-neusis). @fig:rcc-neusis vẽ lại nó.

::: figure fig:rcc-neusis {fig=a5-rcc-neusis width=0.7}
Phép chia ba góc của Archimedes bằng thước có vạch. Góc $3x$ nằm tại tâm $O$ của một đường tròn bán kính $r$, với $B$ trên đường tròn. Một thước đi qua $B$ mang hai vạch $C$ và $D$ cách nhau $r$. Trượt thước cho đến khi $D$ nằm trên đường thẳng qua $O$ và $C$ nằm trên đường tròn. Khi đó góc tại $D$ bằng $x$.
:::

::: remark rem:rcc-neusis-cubic (Vì sao thước có vạch nằm ngoài quy tắc)
Bước “trượt cho đến khi $D$ nằm trên đường thẳng” không phải là giao điểm của các đường thẳng và đường tròn đã vẽ trước đó. Trong tọa độ, nó giải một phương trình bậc ba, cụ thể là @eq:rcc-triple cho $\cos x$. Vậy thước có vạch thoát khỏi phép đếm bậc của @prop:rcc-new-point-degree, và nó cũng gấp đôi được khối lập phương. Các định lý của chương này nói về thước không có vạch.
:::

::: check chk:rcc-trisect
1. Dùng @eq:rcc-triple để chứng minh rằng $2\cos 40^\circ$ là một nghiệm của $x^3 - 3x + 1$.
2. Góc $45^\circ$ có chia ba được không? Góc $30^\circ$ thì sao?
3. Góc $3\theta$ có $\cos 3\theta = -\frac{9}{16}$. Kiểm tra rằng $c = \frac34$ là nghiệm của $4c^3 - 3c = -\frac{9}{16}$. $\theta$ có dựng được không?
:::
