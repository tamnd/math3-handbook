---
title: "Các ứng dụng"
source: content/A15-finite-group-theory/11-cfsg-classification/07-cfsg-uses.md
source_hash: "5a6a0b11"
translator: agent
reviewed_by: ""
---

Một định lý với nội dung là một danh sách thường được dùng theo ba bước. Trước hết, ta quy một câu hỏi về mọi nhóm hữu hạn về một câu hỏi về các nhóm đơn. Sau đó, ta đi qua danh sách và trả lời câu hỏi cho từng họ. Cuối cùng, ta xét 26 nhóm sporadic, chẳng hạn bằng các bảng đặc trưng của chúng. Bước thứ nhất là lý thuyết nhóm bình thường. Bước thứ hai cần định lý phân loại, vì không có nó thì không ai biết rằng danh sách là đầy đủ.

*Mọi định lý của mục này được ghi là chỉ phát biểu đều dựa vào định lý phân loại.* Không định lý nào trong số đó được chứng minh ở đây.

## Hai phần tử là đủ

::: theorem thm:cfsg-simple-generated (Hai phần tử sinh) {lean="none: được phát biểu mà không chứng minh, và cần định lý phân loại"}
Theo định lý phân loại, mỗi nhóm đơn hữu hạn được sinh bởi hai phần tử của nó.
:::

*Định lý này không được chứng minh ở đây.* Với $\mathbb{Z}/p$, một phần tử là đủ, và với $A_n$, ta dễ dàng viết ra hai phép hoán vị. Năm 1962, Steinberg cho hai phần tử sinh với mỗi nhóm đơn kiểu Lie [@steinberg1962]. Aschbacher và Guralnick xét các nhóm sporadic vào năm 1984 [@aschbacherguralnick1984]. Cùng với định lý phân loại, điều này bao quát mọi trường hợp.

Định lý trông như một sự kiện chỉ về các nhóm đơn. Nhưng nó cho một phép thử tính giải được, và phép thử này dùng được trong mọi nhóm hữu hạn.

::: theorem thm:cfsg-two-generated (Tính giải được nhìn thấy trên các cặp) {lean="none: dựa vào một định lý mà Mathlib không có"}
Giả sử @thm:cfsg-simple-generated. Một nhóm hữu hạn $G$ giải được khi và chỉ khi $\langle x, y \rangle$ giải được với mọi $x, y \in G$.
:::

::: proof
Kế hoạch là lấy một nhóm không giải được có cấp nhỏ nhất mà trong đó mọi cặp phần tử đều sinh ra các nhóm con giải được. Ta chứng minh rằng nó là nhóm đơn. Khi đó hai phần tử sinh ra toàn bộ nhóm, và đây là một mâu thuẫn.

*Một chiều.* Nếu $G$ giải được, thì mỗi nhóm con của $G$ giải được theo phần 1 của @thm:solv-closure.

*Chiều kia.* Ta nói rằng một nhóm có tính chất (P) nếu hai phần tử bất kỳ của nó sinh ra một nhóm con giải được. Giả sử có một nhóm hữu hạn có tính chất (P) mà không giải được. Cho $G$ là một nhóm như thế có cấp nhỏ nhất. Nhóm tầm thường giải được, nên $G \ne 1$.

*Nhóm $G$ là nhóm đơn.* Giả sử $N$ là một nhóm con chuẩn tắc với $1 \ne N \ne G$. Hai phần tử của $N$ cũng là hai phần tử của $G$, nên $N$ có tính chất (P). Vì $|N| < |G|$, nhóm $N$ giải được. Bây giờ lấy hai phần tử $xN$ và $yN$ của $G/N$. Chúng sinh ra ảnh của $\langle x, y \rangle$ trong $G/N$. Ảnh này đẳng cấu với một thương của nhóm giải được $\langle x, y \rangle$, nên nó giải được theo phần 2 của @thm:solv-closure. Vậy $G/N$ có tính chất (P). Vì $|G/N| < |G|$, nhóm $G/N$ giải được. Theo phần 3 của cùng định lý ấy, $G$ giải được. Điều này mâu thuẫn với cách chọn $G$.

*Kết thúc.* Theo @thm:cfsg-simple-generated, có $x, y \in G$ sao cho $G = \langle x, y \rangle$. Theo (P), nhóm này giải được, và đây là một mâu thuẫn.
:::

Ở đây định lý phân loại làm cho một chứng minh trở nên ngắn, nhưng nó không cần thiết. Thompson thu được định lý này năm 1968 như một hệ quả của một công trình dài về các nhóm đơn có các nhóm con địa phương giải được [@thompson1968]. Năm 1995, Flavell tìm ra một chứng minh trực tiếp không cần định lý phân loại nào [@flavell1995]. Vậy "được chứng minh nhờ định lý phân loại" không có nghĩa là "chỉ đúng nhờ định lý phân loại". Ta phải tìm chứng minh mới nhất.

## Các nhóm con có chỉ số là lũy thừa nguyên tố

::: theorem thm:cfsg-guralnick (Guralnick) {lean="none: được phát biểu mà không chứng minh, và cần định lý phân loại"}
Cho $G$ là một nhóm đơn hữu hạn không abel, và cho $H$ là một nhóm con thực sự của nó có chỉ số là một lũy thừa của một số nguyên tố. Khi đó, theo định lý phân loại, một trong các trường hợp sau xảy ra.

1. $G \cong A_n$ và $H \cong A_{n-1}$, trong đó $n$ là một lũy thừa của một số nguyên tố.
2. $G \cong \mathrm{PSL}_n(q)$, và $H$ là nhóm con ổn định của một điểm hoặc của một siêu phẳng của không gian xạ ảnh. Chỉ số là $(q^n - 1)/(q - 1)$.
3. $G \cong \mathrm{PSL}_2(11)$ và $H \cong A_5$, với chỉ số 11.
4. $G \cong M_{11}$ và $H \cong M_{10}$, với chỉ số 11, hoặc $G \cong M_{23}$ và $H \cong M_{22}$, với chỉ số 23.
5. $G \cong \mathrm{PSU}_4(2)$, và $H$ có chỉ số 27.
:::

*Định lý này không được chứng minh ở đây*; xem [@guralnick1983]. Nhóm $M_{10}$ là nhóm con ổn định của một điểm trong $M_{11}$. Trong định lý, chỉ số ở phần 2 là một lũy thừa của một số nguyên tố. Đây là một điều kiện mạnh đối với $n$ và $q$.

::: example ex:cfsg-prime-power-index (Các nhóm $\mathrm{PSL}_2(q)$)
Với $n = 2$, chỉ số là $q + 1$, và ta cần cả $q$ lẫn $q + 1$ đều là lũy thừa của số nguyên tố. Một trong hai số là số chẵn, nên một trong hai số là lũy thừa của 2. Với $4 \le q \le 100$, ta đi qua các lũy thừa của 2. Các cặp $(q, q + 1)$ là $(4, 5)$, $(7, 8)$, $(8, 9)$, $(16, 17)$ và $(31, 32)$.

Với $q = 7$, nhóm cấp 168 có một nhóm con cấp 21 và chỉ số 8. Cũng nhóm ấy là $\mathrm{PSL}_3(2)$. Ở đó, phần 2 cho các nhóm con ổn định của các điểm và của các đường thẳng, với chỉ số 7. Nhóm này không có nhóm con nào khác có chỉ số là lũy thừa nguyên tố.
:::

Những danh sách như thế trả lời các câu hỏi về mọi nhóm hữu hạn. Ví dụ, cho $M$ là một nhóm con tối đại của $G$ có chỉ số là một lũy thừa của một số nguyên tố. Khi đó $G$ tác động lên các lớp kề của $M$ như một nhóm nguyên thủy. Nếu nhóm này hầu đơn, thì định lý giới hạn đế của nó trong một vài họ.

## Các nhóm có tính bắc cầu cao

Một nhóm 2-bắc cầu thuộc kiểu afin hoặc kiểu hầu đơn (@exr:onan-two-transitive). Trong trường hợp thứ hai, đế nằm trong danh sách, và ta có thể tìm mọi tác động của nó mà bắc cầu trên các cặp. Trong trường hợp thứ nhất, ta cần các nhóm tuyến tính bắc cầu trên các vectơ khác không [@hering1985]. Bằng cách này, mọi nhóm 2-bắc cầu đều đã biết [@cameron1981; @dixon1996, Chapter 7]. Ta chỉ phát biểu phần cuối của danh sách.

::: theorem thm:cfsg-multiply (Các nhóm 4-bắc cầu) {lean="none: được phát biểu mà không chứng minh, và cần định lý phân loại"}
Cho $G$ là một nhóm hoán vị 4-bắc cầu trên $n$ điểm và không chứa $A_n$. Khi đó, theo định lý phân loại, $G$ là một trong các nhóm $M_{11}$, $M_{12}$, $M_{23}$ và $M_{24}$, với $n = 11$, $12$, $23$ và $24$ theo thứ tự đó.
:::

*Định lý này không được chứng minh ở đây.* Trong bốn nhóm này, chỉ $M_{12}$ và $M_{24}$ là 5-bắc cầu, và không nhóm nào là 6-bắc cầu. Vậy một nhóm 6-bắc cầu chứa $A_n$, như Mục 1.7 đã nói. Chúng tôi không biết chứng minh nào của câu cuối này mà không dùng định lý phân loại. Đó là một câu ngắn về các phép hoán vị, thế mà nó phụ thuộc vào toàn bộ chứng minh của Mục 11.5.

## Tự đẳng cấu ngoài

Giả thuyết Schreier nói rằng $\operatorname{Out}(T)$ giải được với mỗi nhóm đơn hữu hạn $T$. Mục 7.7 đã phát biểu nó, và @thm:onan-scott có nó làm một giả thiết. Chứng minh đi qua danh sách. Với $\mathbb{Z}/p$, nhóm $\operatorname{Out}(T)$ là nhóm cyclic. Với $A_n$ trong đó $n \ge 5$, nó có cấp 2, hoặc 4 khi $n = 6$. Với các nhóm sporadic, cấp của nó là 1 hoặc 2 [@wilson2009]. Các nhóm kiểu Lie có ba loại tự đẳng cấu ngoài: phép liên hợp bởi các ma trận chéo của một nhóm lớn hơn, các tự đẳng cấu của trường, và các phép đối xứng của biểu đồ. Mỗi loại cho một nhóm giải được, và cùng nhau chúng cho một nhóm giải được [@wilson2009]. Với $T = \mathrm{PSL}_3(4)$, ba loại đóng góp theo thứ tự đó là $3$, $2$ và $2$, nên $|\operatorname{Out}(T)| = 12$.

Phép tính trong mỗi họ không dài. Nhưng giả thuyết nói về mọi nhóm đơn, nên chứng minh cần toàn bộ danh sách.

@fig:cfsg-uses tập hợp các định lý của mục này và của mục tiếp theo.

::: figure fig:cfsg-uses {fig=a15-cfsg-uses width=0.98}
Các định lý dựa vào định lý phân loại. Năm hộp bên trái là các phát biểu của mục này, và sáu hộp bên phải thuộc Mục 11.8. Viền nét đứt đánh dấu định lý mà chúng tôi nêu tên được một chứng minh đã in không dùng định lý phân loại.
:::

## Làm sao để nhận ra

Trong một bài báo, việc dùng định lý có thể bị che khuất. Nó có thể nằm trong một bổ đề được trích dẫn. Các dấu hiệu sau đây giúp ta nhận ra.

- Chứng minh nói "theo định lý phân loại" (by the classification), "theo CFSG" (by CFSG), hoặc "bằng cách xem xét các nhóm đơn" (by inspection of the simple groups).
- Chứng minh trích dẫn danh sách các nhóm 2-bắc cầu, các nhóm con tối đại của các nhóm đơn, hoặc giả thuyết Schreier.
- Định lý có một danh sách ngắn các ngoại lệ, trong đó có các nhóm sporadic.

Định lý Burnside về các nhóm cấp $p^aq^b$ không phụ thuộc vào nó. Định lý cấp lẻ và mọi kết quả có chứng minh đầy đủ trong các Chương 1 đến 10 cũng vậy.

::: check chk:cfsg-uses
1. Những lũy thừa nào của số nguyên tố là chỉ số của một nhóm con thực sự của $\mathrm{PSL}_2(8)$? Hãy dùng @thm:cfsg-guralnick.
2. Một nhóm trên 30 điểm là 4-bắc cầu. Những nhóm nào là có thể?
3. Trong chứng minh của @thm:cfsg-two-generated, lập luận sẽ thất bại ở đâu với một nhóm có tính chất (P) mà không hữu hạn?
:::
