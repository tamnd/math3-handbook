---
title: Nếu, thì, và mệnh đề đảo
source: content/S16-euclidean-geometry/01-what-is-a-proof/06-prf-converse.md
source_hash: "435509f1"
translator: agent
reviewed_by: ""
---

Phần lớn các định lý có dạng “nếu $P$ thì $Q$”. Phần $P$ là giả thiết: điều mà định lý giả định. Phần $Q$ là kết luận: điều mà định lý khẳng định. @thm:prf-vertical-angles có giả thiết “hai góc là hai góc đối đỉnh” và kết luận “chúng bằng nhau”. Một định lý ở dạng khác thường cũng đưa được về dạng này. “Hai đường thẳng phân biệt có nhiều nhất một điểm chung” nghĩa là: nếu hai đường thẳng phân biệt có chung các điểm $P$ và $Q$ thì $P = Q$.

## Mệnh đề đảo

Đổi chỗ giả thiết và kết luận, bạn được mệnh đề đảo: “nếu $Q$ thì $P$”. Mệnh đề đảo là một mệnh đề mới. Nó có thể đúng hoặc sai, và một chứng minh của mệnh đề không chứng minh mệnh đề đảo của nó.

::: example ex:prf-vertical-converse (Một mệnh đề đảo sai)
Mệnh đề đảo của @thm:prf-vertical-angles là: “nếu hai góc bằng nhau thì chúng là hai góc đối đỉnh”. Mệnh đề này sai. Lấy một góc $\angle AOC$ bằng $80^\circ$ và tia $OB$ nằm trong miền trong của nó với $\angle AOB = 40^\circ$. Khi đó $\angle BOC = 40^\circ$ theo Tiên đề 4 (c). Hai góc bằng nhau, nhưng chúng không phải là hai góc đối đỉnh, vì chúng có chung cạnh $OB$. Hai góc bằng nhau trong hai tam giác khác nhau thậm chí không ở cùng một điểm. Một phản ví dụ là đủ.
:::

::: example ex:prf-square-converse (Một mệnh đề và mệnh đề đảo của nó dưới dạng tập hợp)
“Nếu một tứ giác là hình vuông thì nó là hình chữ nhật” là đúng: hình vuông có bốn góc vuông. Mệnh đề đảo, “nếu một tứ giác là hình chữ nhật thì nó là hình vuông”, là sai: một hình chữ nhật 2 cm nhân 3 cm không phải là hình vuông. @fig:prf-converse biểu diễn mệnh đề bằng hai tập hợp. Mệnh đề nói rằng tập hợp các hình vuông nằm trong tập hợp các hình chữ nhật. Mệnh đề đảo sẽ nói điều ngược lại.
:::

::: figure fig:prf-converse {fig=s16-prf-converse width=0.53}
Mọi hình vuông đều là hình chữ nhật, nên mệnh đề “nếu một hình là hình vuông thì nó là hình chữ nhật” là đúng. Mệnh đề đảo là sai: hình chữ nhật $R$ không phải là hình vuông.
:::

Khi một mệnh đề và mệnh đề đảo của nó đều đúng, ta nối chúng bằng “khi và chỉ khi”: $P$ khi và chỉ khi $Q$. Một mệnh đề như vậy cần hai chứng minh, mỗi chiều một chứng minh. Mọi định nghĩa đều thuộc loại này. Định nghĩa trung điểm nói: $M$ là trung điểm của $AB$ khi và chỉ khi $M$ nằm giữa $A$ và $B$ và $AM = MB$. Vì vậy ta có thể dùng một định nghĩa theo cả hai chiều mà không cần chứng minh, như @sec:prf-terms đã nói.

::: example ex:prf-statements-table (Các mệnh đề của chương này và mệnh đề đảo của chúng)
| Mệnh đề | Mệnh đề đảo | Mệnh đề đảo đúng? |
| --- | --- | --- |
| Nếu hai góc là hai góc đối đỉnh thì chúng bằng nhau. | Nếu hai góc bằng nhau thì chúng là hai góc đối đỉnh. | Không |
| Nếu hai góc là hai góc kề bù thì tổng của chúng bằng $180^\circ$. | Nếu hai góc có tổng bằng $180^\circ$ thì chúng là hai góc kề bù. | Không |
| Nếu $M$ là trung điểm của $AB$ thì $AM = \frac{1}{2}AB$. | Nếu $AM = \frac{1}{2}AB$ thì $M$ là trung điểm của $AB$. | Không |
| Nếu $B$ nằm giữa $A$ và $C$ thì $AB < AC$. | Nếu $AB < AC$ thì $B$ nằm giữa $A$ và $C$. | Không |

Với hàng thứ hai, lấy một góc $100^\circ$ trong một tam giác và một góc $80^\circ$ trong một tam giác khác. Với hàng thứ ba, một điểm $M$ trên đường tròn tâm $A$ bán kính $\frac{1}{2}AB$ nhưng không nằm trên đường thẳng $AB$ có $AM = \frac{1}{2}AB$. Với hàng cuối, $B$ thậm chí không cần nằm trên đường thẳng $AC$.
:::

Bảng cho thấy mệnh đề đảo thường sai. Nhưng trong hình học, nhiều mệnh đề đảo quan trọng lại đúng, và chúng là những định lý riêng. Chương 2 chứng minh rằng nếu một tam giác có hai cạnh bằng nhau thì hai góc đối diện với chúng bằng nhau. Chương 4 chứng minh định lý đảo: nếu hai góc của một tam giác bằng nhau thì hai cạnh đối diện với chúng bằng nhau. Mỗi định lý cần chứng minh riêng. Từ nay, sau mỗi định lý chính, hãy hỏi về mệnh đề đảo của nó.

## Mệnh đề phản đảo

Từ “nếu $P$ thì $Q$”, ta lập được thêm hai mệnh đề. Mệnh đề phản đảo là “nếu không $Q$ thì không $P$”. Nó luôn đúng khi mệnh đề đúng: nếu $Q$ không xảy ra mà $P$ xảy ra thì theo mệnh đề, $Q$ phải xảy ra. Một chứng minh bằng phản chứng thường chứng minh mệnh đề phản đảo. Trong @thm:prf-lines-meet-once, ta đã chỉ ra: nếu hai đường thẳng có hai điểm chung phân biệt thì chúng là cùng một đường thẳng. Đó là mệnh đề phản đảo của định lý.

::: pitfall pit:prf-converse-used (Dùng nhầm mệnh đề đảo)
“Hai góc đối đỉnh thì bằng nhau. Trong hình, $\angle 1 = \angle 3$. Vậy $\angle 1$ và $\angle 3$ là hai góc đối đỉnh, và hai đường thẳng $AB$ và $CD$ cắt nhau tại $O$.” Bước “vậy chúng là hai góc đối đỉnh” dùng mệnh đề đảo của @thm:prf-vertical-angles, mà mệnh đề này sai. Trước khi dùng một định lý, hãy kiểm tra rằng giả thiết của nó thỏa mãn trong hình của bạn, và bạn dùng nó theo đúng chiều.
:::

::: check chk:prf-converse
1. $P$ là trung điểm của $AB$ trên đường thẳng $\ell$. Viết giả thiết và kết luận của: “Nếu một điểm nằm trên đường vuông góc với $\ell$ tại $P$ thì nó cách đều $A$ và $B$”.
2. Viết mệnh đề đảo của “Nếu hai đường thẳng vuông góc thì chúng cắt nhau”. Mệnh đề đó có đúng không?
3. Viết mệnh đề phản đảo của “Nếu $n^2$ chẵn thì $n$ chẵn”.
:::
