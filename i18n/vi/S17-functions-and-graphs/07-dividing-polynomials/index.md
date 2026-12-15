---
title: "Chia đa thức"
source: content/S17-functions-and-graphs/07-dividing-polynomials/index.md
source_hash: "dbd2125c"
translator: agent
reviewed_by: ""
---

Số 91 chia hết cho 7, vì $91 = 7 \cdot 13$. Số 93 không chia hết cho 7: $93 = 7 \cdot 13 + 2$, và còn dư 2. Đa thức cũng làm việc theo cùng một cách. Đa thức
$$ p(x) = x^3 - 2x^2 - 5x + 6 $$
có chia hết cho $x - 3$ không? Nói cách khác, có một đa thức $q(x)$ với $p(x) = (x - 3)\,q(x)$ không? Và nếu $p(x)$ không chia hết cho một đa thức như $x - 2$, thì phần còn dư là gì?

@fig:pdiv-opening cho các câu trả lời. Hình chia $p(x)$ cho $x - 3$ và cho $x - 2$ theo cùng cách ta chia các số tự nhiên bằng bút và giấy. Phép chia thứ nhất không còn dư gì, và phép chia thứ hai còn dư $-4$:
$$ p(x) = (x - 3)\left(x^2 + x - 2\right), \qquad p(x) = (x - 2)\left(x^2 - 5\right) - 4. $$

::: figure fig:pdiv-opening {fig=s17-pdiv-opening width=1}
Phép chia đa thức $p(x) = x^3 - 2x^2 - 5x + 6$ theo cột. (a) Cho $x - 3$: thương $x^2 + x - 2$ đứng ở trên, và dòng cuối cùng, phần dư, là 0. (b) Cho $x - 2$: thương là $x^2 - 5$ và dư là $-4$.
:::

Trong chương này ta học phương pháp này, phép chia đa thức theo cột, và ta chứng minh rằng nó luôn cho một thương và một dư duy nhất. Với số chia $x - a$, một cách viết gọn chỉ cần các hệ số. Sau đó ta viết một phân thức của các đa thức thành một đa thức cộng với một phân thức thực sự. Cuối cùng ta tìm ước chung lớn nhất của hai đa thức và các nghiệm chung của chúng.

::: note {for=teachers}
Chương này chuyển phép chia có dư từ các số tự nhiên sang các đa thức một biến. Kết quả chính là định lý về phép chia (@thm:pdiv-division): thương và dư tồn tại và duy nhất. Sự tồn tại đến từ phép chia theo cột của Mục 1, và sự duy nhất đến từ các sự kiện về bậc của S15, Chương 3. Mục 3 nối phép chia theo sơ đồ Horner với cách tính lồng nhau của Horner và chuẩn bị cho Chương 8. Mục 4 chuẩn bị cho các tiệm cận xiên của Chương 11. Các lỗi thường gặp nằm ở @pit:pdiv-zero-terms và @pit:pdiv-synthetic-sign.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. chia một đa thức cho một đa thức khác theo cột, và kiểm tra kết quả bằng phép nhân;
2. phát biểu định lý về phép chia, và chứng minh rằng thương và dư là duy nhất;
3. chia cho $x - a$ bằng sơ đồ Horner, và giải thích vì sao nó cho cùng các số như phép chia theo cột;
4. viết một phân thức của các đa thức thành một đa thức cộng với một phân thức thực sự, và dùng dạng này cho các giá trị lớn của $x$;
5. tìm ước chung lớn nhất của hai đa thức bằng thuật toán Euclid, và dùng nó để tìm các nghiệm chung của chúng.

## Kiến thức cần có

Bạn cần ngôn ngữ của S15, Chương 3: [[polynomial|đa thức]] ở dạng chuẩn, [[polynomial-degree|bậc]] và [[leading-coefficient|hệ số cao nhất]], và tích của các đa thức. Hai sự kiện từ đó làm nền cho các chứng minh của chương này: bậc của một tổng không vượt quá bậc lớn hơn (@prop:poly-degree-sum), và bậc của một tích bằng tổng các bậc (@prop:poly-degree-product). Mục 3 dùng cách tính lồng nhau của Horner (@ex:poly-value). Bạn cũng cần [[root-of-polynomial|nghiệm]] của một đa thức từ S15, Chương 6, và phép chia có dư cùng ước chung lớn nhất của các số tự nhiên.
