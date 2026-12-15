---
title: Số nguyên và phép chia
source: content/F1-proofs/08-integers/index.md
source_hash: "aae9163b"
translator: agent
reviewed_by: ""
---

Hãy chia 23 cái kẹo cho 5 em bé, mỗi em được số kẹo như nhau. Mỗi em được 4 cái, và còn thừa 3 cái. Ở trường bạn đã học điều này dưới dạng “23 chia 5 được 4, dư 3”, và bạn viết $23 = 4 \cdot 5 + 3$. Số dư 3 nhỏ hơn 5, vì nếu thừa 5 cái kẹo thì mỗi em có thể được thêm một cái nữa. Sự kiện nhỏ này, phép chia có dư, là công cụ của chương này. Nhờ nó, ta tìm được số lớn nhất chia hết hai số cho trước, ta giải các phương trình như $3x + 5y = 1$ trong tập số nguyên, và ta viết các số trong cơ số 2 hay trong một cơ số bất kỳ. @fig:division-line minh họa phép chia có dư trên trục số.

::: figure fig:division-line {fig=f1-division-line width=0.85}
Phép chia có dư cho 5. Các cung là các bước nhảy 5 đơn vị, từ 0 đến bội lớn nhất của 5 không vượt quá $a$. Đoạn đậm từ bội đó đến $a$ là số dư $r$, với $0 \leq r < 5$. (a) $a = 23$. (b) $a = -7$: số dư là 3, không phải $-2$.
:::

Ở Chương 3 và Chương 6, bạn đã dùng phép chia có dư như một sự kiện học từ phổ thông. Ở đây ta chứng minh nó. Một chứng minh cần một điểm xuất phát, nên chương này bắt đầu bằng danh sách các quy tắc của số nguyên mà cuốn sách thừa nhận. Từ các quy tắc đó và nguyên lý sắp thứ tự tốt ở Chương 7, ta chứng minh mọi điều còn lại: thuật toán chia, thuật toán Euclid tìm ước chung lớn nhất, đẳng thức Bézout, và cách biểu diễn các số theo một cơ số. Hai thuật toán của chương này đã có từ hơn hai nghìn năm trước, và cả hai vẫn đang được dùng trong mỗi máy tính khi nó kiểm tra một trang web bảo mật.

## Mục tiêu

Học xong chương này, bạn có thể:

- phát biểu các quy tắc số học và thứ tự của số nguyên, và chứng minh các hệ quả đơn giản từ chúng;
- chứng minh các sự kiện về tính chia hết từ định nghĩa;
- phát biểu và chứng minh thuật toán chia, với số dư không bao giờ âm;
- tính ước chung lớn nhất của hai số nguyên bằng thuật toán Euclid, và giải thích vì sao thuật toán dừng và cho đúng đáp số;
- tìm các số nguyên $x$ và $y$ với $ax + by = \gcd(a, b)$ bằng thuật toán mở rộng, và xác định khi nào $ax + by = c$ có nghiệm nguyên;
- tính bội chung nhỏ nhất, và dùng đẳng thức $\gcd(a, b) \operatorname{lcm}(a, b) = ab$;
- viết một số tự nhiên trong cơ số $b \geq 2$ bất kỳ, và chứng minh rằng các chữ số của nó là duy nhất.

## Kiến thức cần có

Bạn cần phần logic và các phương pháp chứng minh ở Chương 1 đến Chương 3, và nghĩa của cách nói “$a$ chia hết $b$” mà Chương 3 đã dùng. Từ Chương 6, bạn cần thứ tự bộ phận và biểu đồ Hasse của chúng (@def:hasse-diagram), cho một hình vẽ và một vài bài tập. Từ Chương 7, bạn cần chứng minh bằng quy nạp (@thm:induction), quy nạp mạnh (@thm:strong-induction), nguyên lý sắp thứ tự tốt (@thm:well-ordering) và các số Fibonacci (@def:fibonacci).
