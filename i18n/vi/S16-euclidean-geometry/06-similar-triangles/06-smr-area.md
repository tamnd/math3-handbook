---
title: "Tỉ số độ dài và tỉ số diện tích"
source: content/S16-euclidean-geometry/06-similar-triangles/06-smr-area.md
source_hash: "5511a9b9"
translator: agent
reviewed_by: ""
---

Một bức ảnh được phóng to gấp đôi chiều rộng và gấp đôi chiều cao thì cần nhiều giấy gấp bốn lần. Mục này chứng minh cùng quy tắc đó cho tam giác đồng dạng: độ dài thay đổi theo tỉ số $k$, còn diện tích thay đổi theo $k^2$.

## Đường cao và chu vi

Các cạnh của hai tam giác đồng dạng có tỉ số $k$. Những độ dài khác gắn với các tam giác cũng theo các cạnh.

::: proposition prop:smr-lengths (Các độ dài tương ứng)
Nếu $\triangle ABC \sim \triangle DEF$ với tỉ số của $DEF$ so với $ABC$ là $k$ thì:

(a) đường cao kẻ từ $D$ của $DEF$ bằng $k$ lần đường cao kẻ từ $A$ của $ABC$;

(b) chu vi của $DEF$ bằng $k$ lần chu vi của $ABC$.
:::

::: proof
(a) Gọi $H$ là chân đường cao kẻ từ $A$ xuống đường thẳng $BC$, và $H'$ là chân đường cao kẻ từ $D$ xuống đường thẳng $EF$. Nếu $H = B$ thì góc $B$ là góc vuông, góc $E$ cũng vậy, và $H' = E$; khi đó các đường cao là $AB$ và $DE$, và $DE = k \cdot AB$. Nếu không, hai tam giác $ABH$ và $DEH'$ có góc vuông tại $H$ và $H'$. Các góc của chúng tại $B$ và $E$ bằng nhau. Đó là các góc $B$ và $E$ của hai tam giác khi $H$ và $H'$ nằm trên các tia $BC$ và $EF$. Đó là các góc bù với hai góc này khi các góc $B$ và $E$ tù. Theo @thm:smr-aa, $\triangle ABH \sim \triangle DEH'$, nên $DH' / AH = DE / AB = k$.

(b) Chu vi của $DEF$ là $DE + EF + FD = k \cdot AB + k \cdot BC + k \cdot CA = k (AB + BC + CA)$.
:::

Điều tương tự cũng đúng với các đường trung tuyến và các đường phân giác của hai tam giác (@exr:smr-medians): mỗi độ dài được tam giác xác định đều thay đổi theo hệ số $k$.

## Diện tích

::: theorem thm:smr-area-ratio (Diện tích của hai tam giác đồng dạng)
Nếu $\triangle ABC \sim \triangle DEF$ với tỉ số của $DEF$ so với $ABC$ là $k$ thì
$$ \frac{\operatorname{area}(DEF)}{\operatorname{area}(ABC)} = k^2 . $$
:::

::: proof
Gọi $h$ là đường cao kẻ từ $A$ của $ABC$. Theo @prop:smr-lengths, đường cao kẻ từ $D$ của $DEF$ là $kh$, và $EF = k \cdot BC$. Theo công thức diện tích,
$$ \operatorname{area}(DEF) = \tfrac{1}{2} \cdot EF \cdot kh = \tfrac{1}{2} \cdot k \cdot BC \cdot kh = k^2 \cdot \tfrac{1}{2} \cdot BC \cdot h = k^2 \operatorname{area}(ABC) . $$
:::

@fig:smr-area (a) cho thấy trường hợp $k = 2$ mà không cần công thức. Ba đường trung bình của một tam giác dài bằng một nửa các cạnh song song với chúng (định lý đường trung bình, @thm:pgm-midpoint). Vậy chúng chia tam giác thành 4 tam giác, mỗi tam giác có các cạnh dài bằng một nửa các cạnh của tam giác lớn. 4 tam giác này bằng nhau theo trường hợp c.c.c, nên tam giác lớn có diện tích gấp 4 lần mỗi tam giác nhỏ.

::: figure fig:smr-area {fig=s16-smr-area width=0.75}
(a) Các đường trung bình chia một tam giác thành 4 tam giác, mỗi tam giác đồng dạng với tam giác lớn theo tỉ số $\tfrac{1}{2}$. (b) Hai tam giác đồng dạng: cả đáy và chiều cao đều tăng theo hệ số $k$.
:::

::: example ex:smr-map
Trên một bản đồ tỉ lệ $1 : 50\,000$, một cánh đồng hình tam giác được vẽ với diện tích $2\ \text{cm}^2$. Tỉ số giữa cánh đồng thật và hình vẽ là $k = 50\,000$, nên diện tích thật là $50\,000^2 \cdot 2\ \text{cm}^2 = 5 \cdot 10^9\ \text{cm}^2$. Một mét vuông bằng $10^4\ \text{cm}^2$, nên diện tích này là $500\,000\ \text{m}^2$, tức là 50 héc-ta. Một cách nhanh hơn: 1 cm trên bản đồ là 500 m, nên $1\ \text{cm}^2$ trên bản đồ là $500 \cdot 500 = 250\,000\ \text{m}^2$, và $2\ \text{cm}^2$ là $500\,000\ \text{m}^2$.
:::

::: example ex:smr-half-area
Một đường thẳng song song với $BC$ chia tam giác $ABC$ thành một tam giác $ADE$ và một hình thang có cùng diện tích. $D$ nằm ở đâu? Tam giác $ADE$ đồng dạng với $ABC$ (@lem:smr-parallel-similar) và có diện tích bằng một nửa, nên $k^2 = \tfrac{1}{2}$ và $k = AD / AB = 1/\sqrt{2} \approx 0.707$. Nếu $AB = 10$ cm thì $AD \approx 7.07$ cm. Ở đây tỉ số $AD : AB$ không phải là một phân số, đúng trường hợp của @rem:smr-not-fractions, và định lý Thales vẫn áp dụng được.
:::

::: pitfall pit:smr-area-not-k (Diện tích không thay đổi theo k)
Một tam giác có các cạnh dài gấp đôi thì không có diện tích gấp đôi. Cả đáy và chiều cao đều gấp đôi, nên diện tích trở thành lớn gấp $2 \cdot 2 = 4$ lần. Theo chiều ngược lại, một tam giác có diện tích gấp đôi thì có các cạnh dài gấp $\sqrt{2} \approx 1.41$ lần, chứ không phải gấp đôi.
:::

::: remark rem:smr-polygons-area (Các hình đồng dạng khác)
Mọi đa giác đều có thể chia thành các tam giác bằng các đường chéo (@rem:ara-diagonal). Nếu hai đa giác đồng dạng với tỉ số $k$ thì các tam giác tương ứng cũng đồng dạng với tỉ số $k$, nên mỗi diện tích thay đổi theo $k^2$, và tổng của chúng cũng vậy. Với các hình khối, cùng ý tưởng đó cho $k^3$: một hình lập phương có cạnh gấp đôi được tạo thành từ $2^3 = 8$ hình lập phương có kích thước ban đầu.
:::

::: check chk:smr-area
1. Hai tam giác đồng dạng có tỉ số 3. Tam giác nhỏ hơn có chu vi 12 cm và diện tích $6\ \text{cm}^2$. Tìm chu vi và diện tích của tam giác lớn hơn.
2. Hai tam giác đồng dạng có diện tích $8\ \text{cm}^2$ và $50\ \text{cm}^2$. Tỉ số các cạnh của chúng là bao nhiêu?
3. Ở @fig:smr-intercept (a), $AD : DB = 1 : 2$. Tam giác $ADE$ chiếm bao nhiêu phần diện tích của $ABC$? Còn hình thang $DBCE$ thì sao?
4. Vì sao @fig:smr-area (a) chỉ chứng minh quy tắc cho $k = 2$?
:::
