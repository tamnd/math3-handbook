---
title: "Các trường hợp c.g.c và c.c.c"
source: content/S16-euclidean-geometry/06-similar-triangles/04-smr-sas-sss.md
source_hash: "01cfdd5b"
translator: agent
reviewed_by: ""
---

Với hai tam giác bằng nhau, ta có các trường hợp c.g.c, g.c.g, c.c.c và g.g.c. Với hai tam giác đồng dạng, g.c.g và g.g.c trở thành g.g, vì các cạnh chỉ cần có cùng tỉ số, và g.g cho mọi tỉ số. Hai trường hợp còn lại có phiên bản dùng tỉ số thay cho các cạnh bằng nhau.

::: theorem thm:smr-sas (Trường hợp đồng dạng c.g.c)
Nếu $\angle A = \angle D$ và
$$ \frac{DE}{AB} = \frac{DF}{AC} , $$
thì $\triangle ABC \sim \triangle DEF$.
:::

::: proof
Đặt $k = DE / AB = DF / AC$. Nếu $k = 1$ thì hai tam giác bằng nhau theo trường hợp c.g.c (@def:cgr-axiom-sas). Nếu không, như trong chứng minh của @thm:smr-aa, ta có thể đặt tên các tam giác sao cho $k < 1$. Gọi $B'$ là điểm của cạnh $AB$ với $AB' = DE$, và $C'$ là điểm của cạnh $AC$ với $AC' = DF$; cả hai điểm đều tồn tại theo tiên đề thước thẳng, vì $DE < AB$ và $DF < AC$. Khi đó
$$ \frac{AB'}{AB} = \frac{DE}{AB} = k = \frac{DF}{AC} = \frac{AC'}{AC} , $$
nên $B'C'$ song song với $BC$ theo định lý Thales đảo (@thm:smr-intercept-converse). Theo @lem:smr-parallel-similar, $\triangle AB'C' \sim \triangle ABC$.

Hai tam giác $AB'C'$ và $DEF$ có $AB' = DE$, $AC' = DF$ và các góc xen giữa tại $A$ và $D$ bằng nhau, nên $\triangle AB'C' \cong \triangle DEF$ theo trường hợp c.g.c. Tam giác $DEF$ có các góc và các cạnh giống như $AB'C'$, và $AB'C'$ đồng dạng với $ABC$, nên $\triangle ABC \sim \triangle DEF$.
:::

Bước cuối cùng dùng một sự kiện nhỏ: nếu một tam giác bằng tam giác thứ hai, và tam giác thứ hai đồng dạng với tam giác thứ ba, thì tam giác thứ nhất đồng dạng với tam giác thứ ba. Hai tam giác bằng nhau có các góc bằng nhau và các cạnh bằng nhau, nên các góc và các tỉ số trong định nghĩa được chuyển sang ngay. @exr:smr-equivalence yêu cầu liệt kê đầy đủ các sự kiện như vậy.

::: theorem thm:smr-sss (Trường hợp đồng dạng c.c.c)
Nếu
$$ \frac{DE}{AB} = \frac{EF}{BC} = \frac{FD}{CA} , $$
thì $\triangle ABC \sim \triangle DEF$.
:::

::: proof
Gọi $k$ là tỉ số chung. Nếu $k = 1$ thì hai tam giác bằng nhau theo trường hợp c.c.c (@thm:cgr-sss). Nếu không, ta có thể đặt tên chúng sao cho $k < 1$, và đặt các điểm $B'$ trên $AB$ và $C'$ trên $AC$ với $AB' = DE$ và $AC' = DF$, như trong chứng minh của @thm:smr-sas. Một lần nữa $AB'/AB = k = AC'/AC$, nên $B'C'$ song song với $BC$, và $\triangle AB'C' \sim \triangle ABC$ với tỉ số $k$. Đặc biệt, $B'C' = k \cdot BC = EF$. Bây giờ hai tam giác $AB'C'$ và $DEF$ có ba cặp cạnh bằng nhau, nên chúng bằng nhau theo trường hợp c.c.c, và như trên, $\triangle ABC \sim \triangle DEF$.
:::

Trong cả hai chứng minh, trước hết ta chỉ ra bản sao $AB'C'$ đồng dạng với $ABC$ nhờ đường song song, rồi chỉ ra nó bằng $DEF$ nhờ một trường hợp bằng nhau của Chương 2. Đó là toàn bộ phương pháp của chương này.

::: example ex:smr-sss-test
Hai tam giác có các cạnh 4, 6, 8 và 6, 9, 12 có đồng dạng không? Khi xếp các cạnh theo thứ tự tăng dần, các tỉ số là $6/4 = 9/6 = 12/8 = 1.5$, nên chúng đồng dạng theo @thm:smr-sss, với các cạnh ngắn nhất tương ứng với nhau. Hai tam giác có các cạnh 4, 6, 8 và 6, 9, 13 thì không đồng dạng. Nếu chúng đồng dạng, sự tương ứng phải đưa cạnh dài nhất thành cạnh dài nhất, vì cạnh dài nhất đối diện với góc lớn nhất (@thm:iso-larger-side). Nhưng $13/8 \ne 1.5$.
:::

::: example ex:smr-sas-crossed
Trong tam giác $ABC$, $AB = 12$ và $AC = 9$. Điểm $D$ nằm trên $AC$ với $AD = 4$, và $E$ nằm trên $AB$ với $AE = 3$. Hai tam giác $ADE$ và $ABC$ có chung góc tại $A$. Với sự tương ứng $D \to C$, $E \to B$, tỉ số của các cạnh kề góc $A$ là $AD / AC = 4/9$ và $AE / AB = 3/12$, hai tỉ số này khác nhau. Với sự tương ứng $D \to B$, $E \to C$, chúng là $AD / AB = 4/12 = 1/3$ và $AE / AC = 3/9 = 1/3$. Góc tại $A$ là góc chung, nên $\triangle ADE \sim \triangle ABC$ theo @thm:smr-sas, với tỉ số $\tfrac{1}{3}$. Do đó $DE = \tfrac{1}{3} BC$, dù $DE$ không song song với $BC$. Một đường thẳng song song với $BC$ sẽ cắt $AC$ và $AB$ theo cùng một tỉ số (@thm:smr-intercept), nhưng $4/9$ và $3/12$ khác nhau.
:::

## Những dấu hiệu sai

Không phải bộ điều kiện nào cũng là một trường hợp đồng dạng. Với hai tam giác bằng nhau, hai cạnh và một góc không xen giữa chúng không xác định được tam giác (@pit:cgr-ssa). Cùng ví dụ đó cũng phá vỡ phiên bản dùng tỉ số.

::: pitfall pit:smr-ssa (c.c.g không phải là một trường hợp đồng dạng)
Cho $D$ là một điểm của $AB$ ở @fig:smr-converse-fail. Hai tam giác $ADE$ và $ADE'$ có chung cạnh $AD$, chung góc tại $A$, và $DE = DE'$. Vậy hai cạnh $AD$, $DE$ và góc tại $A$, không xen giữa hai cạnh đó, đều khớp nhau, và tỉ số của các cạnh này bằng 1. Nhưng $AE \ne AE'$, nên hai tam giác không bằng nhau. Chúng cũng không đồng dạng với sự tương ứng $A \to A$, $D \to D$, $E \to E'$, vì sự tương ứng đó có tỉ số $AD / AD = 1$, mà hai tam giác đồng dạng với tỉ số 1 thì bằng nhau.
:::

Với tam giác, các góc xác định tỉ số của các cạnh (@thm:smr-aa), và các tỉ số xác định các góc (@thm:smr-sss). Với các đa giác có nhiều cạnh hơn, cả hai điều này đều không đúng.

::: pitfall pit:smr-polygons (Các góc bằng nhau không làm cho hai đa giác đồng dạng)
Hai đa giác đồng dạng khi các đỉnh của chúng tương ứng với nhau sao cho các góc tương ứng bằng nhau và các cạnh tương ứng có cùng một tỉ số. Ở @fig:smr-not-similar (a), hình vuông và hình chữ nhật có các góc bằng nhau, nhưng các cạnh của hình vuông là $1, 1, 1, 1$ còn các cạnh của hình chữ nhật là $2, 1, 2, 1$, nên các tỉ số không bằng nhau. Ở (b), hình vuông và hình thoi có các cạnh bằng nhau, nhưng các góc của hình thoi là $60^\circ$ và $120^\circ$. Một tam giác thì cứng: ba thanh nối với nhau ở các đầu tạo thành một khung không thể đổi hình dạng. Bốn thanh có thể bị đẩy từ hình vuông thành hình thoi. Vì vậy cổng và mái nhà có các thanh chéo.
:::

::: figure fig:smr-not-similar {fig=s16-smr-not-similar width=0.75}
(a) Một hình vuông và một hình chữ nhật không phải hình vuông có cùng các góc, đều là góc vuông. (b) Một hình vuông và một hình thoi có cả bốn cạnh theo cùng một tỉ số, nhưng các góc của chúng khác nhau.
:::

::: check chk:smr-sas-sss
1. Một tam giác có các cạnh 5, 7, 10. Nó có đồng dạng với tam giác có các cạnh 15, 21, 30 không? Với tam giác có các cạnh 10, 14, 21 thì sao?
2. Trong hai tam giác $ABC$ và $DEF$, $\angle B = \angle E$, $AB = 4$, $BC = 6$, $DE = 6$ và $EF = 9$. Chúng có đồng dạng không? Trường hợp nào áp dụng được?
3. Hai hình chữ nhật có kích thước 3 x 5 và 6 x 10. Chúng có đồng dạng không? Còn 3 x 5 và 5 x 7 thì sao?
4. Chứng minh của @thm:smr-sss dùng trường hợp bằng nhau nào của Chương 2?
:::
