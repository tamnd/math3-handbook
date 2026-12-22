---
title: "Miền đa giác và các tiên đề diện tích"
source: content/S16-euclidean-geometry/10-area-of-polygons/01-ara-axioms.md
source_hash: "945a444c"
translator: agent
reviewed_by: ""
---

Trong cuốn sách này, một tam giác là ba đoạn thẳng. Diện tích của nó thuộc về phần mặt phẳng mà ba đoạn thẳng đó bao quanh. Vì vậy trước hết ta đặt tên cho phần đó. Một điểm nằm trong tam giác $ABC$ khi có đủ ba điều sau. Nó nằm cùng phía với $A$ đối với đường thẳng $BC$, cùng phía với $B$ đối với đường thẳng $CA$, và cùng phía với $C$ đối với đường thẳng $AB$ (Tiên đề 3, @def:prf-axiom-plane). Tam giác cùng với các điểm nằm trong nó là *miền tam giác* $ABC$.

::: definition def:ara-polygonal-region (Miền đa giác)
Một **miền đa giác** là một hình có thể cắt thành hữu hạn miền tam giác, sao cho hai miền bất kỳ trong số đó gặp nhau nhiều nhất tại một đỉnh chung hoặc một phần của một cạnh chung. Hai miền *không chồng lên nhau* khi không có điểm nào nằm trong cả hai miền. Chúng có thể có chung các điểm trên biên.
:::

Miền của một đa giác lồi là một miền đa giác: các đường chéo kẻ từ một đỉnh cắt nó thành các tam giác, như trong chứng minh của @thm:pll-polygon-sum. @fig:ara-regions cho thấy một miền có chỗ lõm, được cắt thành các tam giác theo hai cách. Hình chữ L của @fig:ara-opening là một miền đa giác, và một hình gồm hai hình vuông chỉ chạm nhau tại một góc cũng vậy. Một hình tròn thì không, vì không có tập hữu hạn tam giác nào lấp đầy nó một cách chính xác.

::: figure fig:ara-regions {fig=s16-ara-regions width=0.7}
Một miền đa giác được cắt thành các tam giác theo hai cách. (a) Năm tam giác. (b) Bốn tam giác. Các tiên đề diện tích cho miền đó một số duy nhất, dù ta cắt theo cách nào.
:::

## Các tiên đề

Ta viết $\operatorname{area}(R)$ để chỉ diện tích của miền $R$, và $\operatorname{area}(ABC)$ hoặc $\operatorname{area}(ABCD)$ để chỉ diện tích miền của một tam giác hoặc một đa giác.

::: definition def:ara-axiom-area (Tiên đề 7: diện tích)
Với mỗi miền đa giác $R$, có một số $\operatorname{area}(R)$, gọi là diện tích của nó, với các tính chất sau.

(a) $\operatorname{area}(R) \ge 0$.

(b) Nếu $\triangle ABC \cong \triangle DEF$ thì $\operatorname{area}(ABC) = \operatorname{area}(DEF)$.

(c) Nếu $R$ gồm hai miền đa giác $R_1$ và $R_2$ không chồng lên nhau thì $\operatorname{area}(R) = \operatorname{area}(R_1) + \operatorname{area}(R_2)$.

(d) Miền của một hình chữ nhật có các cạnh $a$ và $b$ có diện tích $ab$.
:::

Phần (d) với $a = b = 1$ nói rằng hình vuông đơn vị có diện tích 1. Khi thước của Tiên đề 2 đo bằng xentimét, hình vuông đơn vị là một xentimét vuông, và diện tích được tính bằng cm². Phần (c) mở rộng ngay cho số mảnh bất kỳ: cắt ra từng mảnh một. Phần (b) chỉ nói về tam giác. Hai đa giác bằng nhau cũng có diện tích bằng nhau, vì cùng một cách cắt thành tam giác dùng được cho cả hai, và các tam giác tương ứng bằng nhau.

Hãy đọc tiên đề này thật cẩn thận. Nó không nói cách tìm diện tích của một miền. Nó nói rằng mỗi miền có một diện tích, là một số duy nhất, và bốn quy tắc trên đều đúng. Vì vậy @fig:ara-regions (a) và (b) phải cho cùng một tổng. Đó có phải là một mối nguy không? Liệu hai cách cắt một miền có thể cho hai tổng khác nhau, khiến không có số nào như thế tồn tại? @rem:ara-safe ở @sec:ara-polygons sẽ quay lại câu hỏi này.

::: example ex:ara-l-shape (Hình chữ L ở phần mở đầu)
Hình chữ L của @fig:ara-opening (a) gồm một hình chữ nhật có các cạnh 2 và 1 và một hình vuông đơn vị, hai hình này không chồng lên nhau. Theo (d) và (c), diện tích của nó là $2 \cdot 1 + 1 = 3$. Hình vuông ở (b) có diện tích $\sqrt3 \cdot \sqrt3 = 3$ theo (d). Tiên đề trả lời câu hỏi thứ nhất ở phần mở đầu: một hình vuông có cạnh $\sqrt3$ có diện tích 3 vì Tiên đề 7 (d) nói như vậy.
:::

::: proposition prop:ara-parts (Một phần có diện tích không lớn hơn toàn thể)
Nếu một miền đa giác $S$ gồm hai miền đa giác $R$ và $T$ không chồng lên nhau thì $\operatorname{area}(R) \le \operatorname{area}(S)$, và $\operatorname{area}(T) = \operatorname{area}(S) - \operatorname{area}(R)$.
:::

::: proof
Theo (c), $\operatorname{area}(S) = \operatorname{area}(R) + \operatorname{area}(T)$, và theo (a), $\operatorname{area}(T) \ge 0$.
:::

## Vì sao hình chữ nhật là một tiên đề

::: remark rem:ara-rectangle-axiom (Ta có thể chứng minh phần (d) không?)
Giả sử ta giữ (a), (b) và (c), và thay (d) bằng quy tắc yếu hơn: hình vuông đơn vị có diện tích 1. Ta đi được bao xa? Các hình vuông cạnh 1 bằng nhau, nên chúng có diện tích bằng nhau (cắt mỗi hình thành hai tam giác bằng nhau). Một hình chữ nhật có các cạnh 3 và 2 gồm 6 hình vuông đơn vị, như ở @fig:ara-rectangle (a), nên diện tích của nó là 6. Cách làm này đúng với mọi số tự nhiên. Tiếp theo, hình vuông đơn vị gồm $q^2$ hình vuông nhỏ có cạnh $\tfrac1q$, nên mỗi hình vuông nhỏ có diện tích $\tfrac1{q^2}$. Một hình chữ nhật có các cạnh $\tfrac pq$ và $\tfrac rq$ gồm $pr$ hình vuông nhỏ, nên diện tích của nó là $\tfrac{pr}{q^2} = \tfrac pq \cdot \tfrac rq$ (@fig:ara-rectangle (b)). Hai phân số bất kỳ đều có thể viết với cùng một mẫu số, nên (d) đúng khi cả hai cạnh đều là phân số.

Với một cạnh như $\sqrt2$, cách đếm không dùng được nữa. Lấy hình chữ nhật $R$ có các cạnh $\sqrt2$ và $1$. Nó chứa một hình chữ nhật có các cạnh $1.41$ và $1$, và nó là một phần của một hình chữ nhật có các cạnh $1.42$ và $1$. Theo @prop:ara-parts, $1.41 \le \operatorname{area}(R) \le 1.42$. Với nhiều chữ số thập phân hơn của $\sqrt2$, các cận càng gần nhau, và số duy nhất nằm giữa tất cả các cận đó là $\sqrt2$. Vậy (d) cũng đúng ở đây, nhưng chứng minh cần phép kẹp này, một giới hạn, và các số thực đứng sau nó. Euclid đã gặp cùng vấn đề đó với các tỉ số, như @rem:smr-not-fractions đã kể. Ta lấy (d) làm tiên đề và dành công sức cho hình học. @exr:ara-fractions yêu cầu bạn viết đầy đủ các bước cho trường hợp phân số.
:::

::: figure fig:ara-rectangle {fig=s16-ara-rectangle width=0.62}
(a) Một hình chữ nhật có các cạnh 3 và 2 gồm 6 hình vuông đơn vị. (b) Hình vuông đơn vị gồm 9 hình vuông có cạnh $\tfrac13$. Hình chữ nhật tô đậm có các cạnh $\tfrac23$ và $\tfrac13$ gồm 2 hình vuông như thế, nên diện tích của nó là $\tfrac29$.
:::

::: pitfall pit:ara-perimeter (Chu vi bằng nhau, diện tích khác nhau)
Một sai lầm thường gặp là nghĩ rằng các hình có chu vi bằng nhau thì có diện tích bằng nhau. Một hình chữ nhật có các cạnh 9 cm và 1 cm và một hình vuông có cạnh 5 cm đều có chu vi 20 cm. Diện tích của chúng là 9 cm² và 25 cm². Cắt và di chuyển các mảnh giữ nguyên diện tích, nhưng có thể làm chu vi thay đổi bao nhiêu cũng được.
:::

::: check chk:ara-axioms
1. Một miền gồm một hình vuông có cạnh 4 cm và một hình chữ nhật có các cạnh 4 cm và 3 cm, hai hình có chung một cạnh. Những phần nào của Tiên đề 7 cho diện tích của nó, và diện tích đó bằng bao nhiêu?
2. Một hình gồm hai tam giác chỉ có chung một đỉnh có phải là một miền đa giác không?
3. Vì sao Tiên đề 7 (b) chỉ nói về tam giác, mà không nói về mọi đa giác?
:::
