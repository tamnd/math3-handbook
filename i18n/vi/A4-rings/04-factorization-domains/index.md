---
title: Miền Euclid, miền iđêan chính và miền phân tích duy nhất
source: content/A4-rings/04-factorization-domains/index.md
source_hash: "0ba70cdb"
translator: agent
reviewed_by: ""
---

Trong các số nguyên, $6 = 2 \cdot 3$, và không có phân tích nào khác ra thừa số nguyên tố. Bây giờ hãy làm việc trong vành $\mathbb{Z}[\sqrt{-5}]$ gồm các số $a + b\sqrt{-5}$ với $a$ và $b$ nguyên. Ở đó $6$ có một phân tích thứ hai,
$$ 6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5}) . $$
Không nhân tử nào trong bốn nhân tử tách được thêm nữa, và không nhân tử nào ở vế trái bằng một phần tử khả nghịch nhân với một nhân tử ở vế phải (@fig:ufd-opening). Vậy phân tích thành các mảnh không tách được không duy nhất trong vành này.

::: figure fig:ufd-opening {fig=a4-ufd-opening width=0.9}
Hai cây nhân tử của $6$ trong $\mathbb{Z}[\sqrt{-5}]$. Trái: $6 = 2 \cdot 3$. Phải: $6 = (1 + \sqrt{-5})(1 - \sqrt{-5})$. Dưới mỗi lá là chuẩn $a^2 + 5b^2$ của nó. Các chuẩn là 4, 9, 6 và 6, và không phần tử nào của vành có chuẩn 2 hoặc 3, nên không lá nào tách được.
:::

Chương này hỏi những miền nguyên nào giống $\mathbb{Z}$. Trước hết chương tách hai tính chất trùng nhau trong $\mathbb{Z}$: một phần tử bất khả quy không tách được, và một phần tử nguyên tố chia hết một nhân tử của mỗi tích mà nó chia hết. Sau đó chương dựng một chuỗi các điều kiện, mỗi điều kiện yếu hơn điều kiện trước. Một miền Euclid có phép chia có dư. Một miền iđêan chính chỉ có các iđêan chính. Một miền phân tích duy nhất có phân tích duy nhất thành các phần tử bất khả quy. Mỗi điều kiện kéo theo điều kiện tiếp theo, và các chứng minh là các chứng minh của F1 cho các số nguyên, viết lại cho các iđêan.

Các số nguyên Gauss $\mathbb{Z}[i]$ là ví dụ chính. Chúng có phép chia có dư, nên chúng có phân tích duy nhất. Các phần tử nguyên tố của $\mathbb{Z}[i]$ trả lời một câu hỏi cũ: những số nguyên tố nào là tổng của hai bình phương? Một gói Go tính ước chung lớn nhất và phân tích trong $\mathbb{Z}[i]$. Chương kết thúc với các vành mà ở đó phân tích không duy nhất, và với các iđêan mà Kummer và Dedekind đã phát minh để sửa điều đó.

## Mục tiêu

Học xong chương này, bạn có thể:

- chuyển quan hệ chia hết thành quan hệ bao hàm của các iđêan chính, và xác định khi nào hai phần tử là liên kết;
- phân biệt phần tử bất khả quy với phần tử nguyên tố, và chứng minh rằng 2 là bất khả quy nhưng không nguyên tố trong $\mathbb{Z}[\sqrt{-5}]$;
- chia có dư trong $\mathbb{Z}[i]$, và chạy thuật toán Euclid mở rộng ở đó;
- chứng minh rằng một miền Euclid là một miền iđêan chính, và một miền iđêan chính là một miền phân tích duy nhất;
- tìm các phần tử nguyên tố của $\mathbb{Z}[i]$, phân tích một số nguyên Gauss, và xác định những số nguyên tố nào là tổng của hai bình phương;
- chứng minh rằng phân tích không duy nhất trong $\mathbb{Z}[\sqrt{-5}]$, $\mathbb{Z}[\sqrt{-3}]$ và trong vành các đa thức không có số hạng chứa $x$.

## Kiến thức cần có

Từ Chương 3 bạn cần [[integral-domain|miền nguyên]], các [[quadratic-integer-ring|vành số nguyên bậc hai]] $\mathbb{Z}[\sqrt d]$ và [[ring-norm|chuẩn]] của chúng. Từ Chương 1 và Chương 2 bạn cần [[ring-unit|phần tử khả nghịch]], [[ideal|iđêan]], [[principal-ideal|iđêan chính]], [[prime-ideal|iđêan nguyên tố]] và [[maximal-ideal|iđêan tối đại]]. Từ F1 bạn cần quan hệ [[divides|chia hết]], [[greatest-common-divisor|ước chung lớn nhất]], [[euclidean-algorithm|thuật toán Euclid]], [[bezout-identity|đẳng thức Bézout]], [[euclid-lemma|bổ đề Euclid]] và [[prime-factorization|phân tích ra thừa số nguyên tố]] (Chương 8 và Chương 9). Từ A2, Chương 5 bạn cần [[irreducible-polynomial|đa thức bất khả quy]] và phân tích duy nhất trong $F[x]$.
