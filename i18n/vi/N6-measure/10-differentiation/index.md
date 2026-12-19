---
title: "Hàm cực đại và định lý vi phân Lebesgue"
source: content/N6-measure/10-differentiation/index.md
source_hash: "9ed06dcb"
translator: agent
reviewed_by: ""
---

Lấy trung bình một hàm $f$ trên một cửa sổ nhỏ quanh $x$. Với $f$ liên tục, trung bình dần tới $f(x)$ khi cửa sổ co lại. Chương 1 đã nói rằng với mọi hàm khả tích $f$ điều này đúng tại hầu hết mọi $x$ (@rem:riem-milestone). Chương này chứng minh điều đó. @fig:ldiff-opening cho thấy các trung bình của một hàm bậc thang, và giá trị lớn nhất của chúng, tức hàm cực đại, là công cụ chi phối chứng minh.

::: figure fig:ldiff-opening {fig=n6-ldiff-opening width=0.95}
Bên trái: hàm bậc thang $f$ với $f = 1$ trên $[0, 1)$, $f = 2$ trên $[1, 1.5]$ và $f = 0$ ở những chỗ khác (màu mực), và các trung bình $A_r f$ của nó trên các cửa sổ $(x - r, x + r)$ với $r = 0.3$ (màu xám) và $r = 0.05$ (màu nhấn). Bên phải: hàm cực đại $Mf$, giá trị lớn nhất của mọi trung bình đó (màu nhấn), với $f$ màu mực. Xa các bậc, $Mf(x)$ giảm như $\frac{1}{|x|}$, và nó không khả tích.
:::

Ta lấy trung bình trên các hình cầu trong $\mathbb{R}^n$ (@sec:ldiff-averages). Một bổ đề phủ của Vitali chọn ra các hình cầu rời nhau từ một họ hữu hạn (@sec:ldiff-vitali-lemma). Nó cho bất đẳng thức cực đại của Hardy và Littlewood (@sec:ldiff-maximal), và cùng với đó là định lý vi phân Lebesgue và định lý mật độ (@sec:ldiff-theorem). Các hình cầu có thể được thay bằng các tập co lại đều, như các khoảng nhị phân (@sec:ldiff-nicely). Trên đường thẳng, định lý suy ra định lý cơ bản của giải tích cho tích phân Lebesgue và các hàm liên tục tuyệt đối (@sec:ldiff-ftc). Cuối cùng, mọi hàm tăng khả vi hầu khắp nơi (@sec:ldiff-monotone).

## Mục tiêu

Sau chương này bạn có thể:

- tính các trung bình trên hình cầu và các hàm cực đại, và giải thích vì sao $Mf$ không khả tích;
- chứng minh bổ đề phủ Vitali và bất đẳng thức cực đại, và dùng chúng để chứng minh định lý vi phân;
- tìm các điểm Lebesgue của một hàm và các điểm mật độ của một tập;
- lấy trung bình trên các tập co lại đều và trên các đơn vị xấp xỉ;
- chứng minh định lý cơ bản của giải tích cho các hàm liên tục tuyệt đối;
- chứng minh rằng các hàm tăng và các hàm có biến phân bị chặn khả vi hầu khắp nơi.

## Kiến thức cần có

Từ Chương 3 bạn cần sự mở rộng của một tiền độ đo, tính chính quy, các độ đo Lebesgue-Stieltjes và độ đo Lebesgue trên $\mathbb{R}^n$ (@thm:omeas-extension, @thm:omeas-regularity, @thm:omeas-stieltjes, @prop:omeas-dilation). Từ Chương 5 đến Chương 7 bạn cần bất đẳng thức Markov, tính liên tục tuyệt đối của tích phân, định lý hội tụ bị trội và định lý Tonelli (@prop:lint-markov, @thm:lint-absolute-continuity, @thm:mct-dominated, @thm:fub-tonelli). Từ Chương 8 bạn cần các lớp trù mật và các hàm làm trơn (@thm:lsp-dense, @def:lsp-mollifier), và từ Chương 9 định lý Radon-Nikodym và phân tích Lebesgue (@thm:radn-radon-nikodym, @thm:radn-lebesgue-decomposition). Từ N3 bạn cần các hàm có biến phân bị chặn và hàm Cantor (@thm:bv-jordan, @prop:bv-cantor-function).
