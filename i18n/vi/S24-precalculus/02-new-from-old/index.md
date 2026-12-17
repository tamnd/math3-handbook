---
title: "Hàm số mới từ hàm số cũ: tổng, tích, thương và hàm hợp"
source: content/S24-precalculus/02-new-from-old/index.md
source_hash: "88f65690"
translator: agent
reviewed_by: ""
---

Hãy vẽ đường thẳng $y = x$ và sóng $y = \sin x$ trên cùng một hệ trục. Bây giờ cộng hai độ cao tại mỗi điểm, rồi nhân chúng với nhau. Đồ thị của $y = x + \sin x$ đi lên như đường thẳng và uốn lượn quanh nó. Đồ thị của $y = x \sin x$ dao động giữa các đường thẳng $y = x$ và $y = -x$, và biên độ dao động lớn dần khi $x$ ra xa 0. Bạn có thể đoán trước một đồ thị như vậy từ hai đồ thị tạo nên nó, trước khi tính một giá trị nào không?

::: figure fig:nfo-opening {fig=s24-nfo-opening width=0.95}
Bên trái: tổng $y = x + \sin x$ (nét liền) uốn lượn quanh đường thẳng $y = x$ (nét đứt) và nằm giữa $y = x - 1$ và $y = x + 1$. Bên phải: tích $y = x \sin x$ (nét liền) dao động giữa các đường thẳng $y = x$ và $y = -x$ (nét đứt), và chạm vào chúng tại những chỗ $\sin x = \pm 1$.
:::

@fig:nfo-opening cho thấy cả hai câu trả lời. Phần lớn các hàm số bạn gặp trong khoa học được dựng từ mười hai hàm số của Chương 1 theo vài cách: ta cộng chúng, nhân chúng, chia chúng, và đặt hàm này vào trong hàm kia. Chương này đọc đồ thị của hàm số mới từ đồ thị của các thành phần, và tìm những số mà tại đó hàm số mới xác định.

::: note {for=teachers}
@sec:nfo-sums-products cộng và nhân các hàm số và đọc kết quả từ đồ thị của các thành phần, với ví dụ chính là sóng tắt dần. @sec:nfo-quotients chia các hàm số: tiệm cận đứng, điểm bị khuyết, dấu, và thương $\frac{\sin x}{x}$ ở gần 0, bị kẹp giữa $\cos x$ và 1. @sec:nfo-compositions đặt một hàm số vào trong một hàm số khác, tách một công thức thành một chuỗi các bước đơn giản, và cho thấy thứ tự là quan trọng. @sec:nfo-transformations xét $a f(b(x - c)) + d$ bằng một quy tắc duy nhất, và so sánh $|f(x)|$ với $f(|x|)$. @sec:nfo-domain-hunt tìm tập xác định của một hàm số kết hợp bằng cách giải một điều kiện cho mỗi thành phần. Các lỗi thường gặp là đọc $f(g(x))$ như một tích, tịnh tiến $f(2x - 6)$ đi 6 thay vì 3, và rút gọn công thức trước rồi đánh mất một điểm của tập xác định, như trong $\ln (x^2) = 2 \ln x$. Hãy yêu cầu học sinh phác họa các thành phần trước khi phác họa toàn bộ.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. phác họa tổng và tích của hai hàm số từ đồ thị của chúng;
2. cho biết một thương có tiệm cận đứng, điểm bị khuyết hay không điểm ở đâu, và tìm dấu của nó trên mỗi khoảng;
3. giải thích vì sao $\frac{\sin x}{x}$ tiến gần 1 khi $x$ tiến gần 0;
4. viết một công thức như $e^{-x^2}$ hay $\sqrt{1 - x^2}$ thành một chuỗi các hàm số đơn giản;
5. phác họa $y = a f(b(x - c)) + d$ từ đồ thị của $f$;
6. tìm tập xác định của một hàm số được dựng từ căn, lôgarit và phân thức.

## Kiến thức cần có

Từ S17, bạn cần [[function-value|giá trị của hàm số]], [[natural-domain|tập xác định tự nhiên]], [[function-composition|hàm hợp]], các phép [[vertical-shift|tịnh tiến]] và [[vertical-stretch|co giãn]] một đồ thị, các [[even-function|hàm số chẵn]] và [[odd-function|hàm số lẻ]], các [[vertical-asymptote|tiệm cận đứng]] và [[hole-of-graph|điểm bị khuyết]] của một [[rational-function|hàm phân thức]], và [[sign-chart|bảng xét dấu]]. Từ S19, bạn cần [[unit-circle|đường tròn đơn vị]], [[radian|radian]] và đồ thị của sin và côsin. Từ Chương 1, bạn cần đồ thị của mười hai hàm số cơ bản.
