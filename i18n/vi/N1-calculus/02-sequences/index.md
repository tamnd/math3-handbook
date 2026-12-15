---
title: Dãy số và giới hạn
source: content/N1-calculus/02-sequences/index.md
source_hash: "e0e0c422"
translator: agent
reviewed_by: ""
---

Phương pháp chia đôi ở Chương 1 cho các khoảng $[1, 2]$, $[1, \tfrac32]$, $[\tfrac54, \tfrac32]$, và cứ thế tiếp tục. Các đầu mút trái $1, 1, \tfrac54, \tfrac{11}{8}, \dots$ của chúng dồn dần về $\sqrt{2}$. Ở trường phổ thông, bạn nói rằng các số như vậy “tiến tới” $\sqrt{2}$, hay “gần nó bao nhiêu cũng được”. Chương này biến những lời đó thành một định nghĩa mà bạn kiểm tra được. @fig:seq-sequence-plot vẽ hai cách hình dung một dãy mà ta dùng trong suốt chương.

::: figure fig:seq-sequence-plot {fig=n1-sequence-plot width=1}
Dãy $a_n = 1 + (-1)^{n+1}/n$, tức là $2, \tfrac12, \tfrac43, \tfrac34, \tfrac65, \dots$, được vẽ theo hai cách. (a) Trên trục số, các số hạng dồn quanh 1 từ cả hai phía, nhưng thứ tự của các số hạng bị mất. (b) Khi vẽ các điểm $(n, a_n)$ trên trục chỉ số, thứ tự vẫn hiện rõ, và các số hạng dồn về đường nét đứt ở độ cao 1.
:::

Định nghĩa nói rằng: với mỗi dung sai $\varepsilon > 0$, kể từ một chỉ số nào đó, mọi số hạng đều cách giới hạn chưa tới $\varepsilon$. Định nghĩa có ba lượng từ, và phần lớn chương này là để luyện đọc và dùng chúng. Ta chứng minh rằng giới hạn là duy nhất, rằng một dãy hội tụ thì bị chặn, và rằng giới hạn tương thích với tổng, tích, thương và bất đẳng thức. Sau đó ta tính những giới hạn mà các chương sau dùng đi dùng lại: $1/n$, $r^n$, $\sqrt[n]{c}$, $\sqrt[n]{n}$ và $n^k/r^n$. Chương kết thúc với các dãy tăng lên không bị chặn.

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh từ định nghĩa rằng một dãy cho trước dần tới một giới hạn cho trước, và tìm một chỉ số $N$ ứng với một $\varepsilon$ cho trước;
- chứng minh rằng một dãy không hội tụ, bằng cách phủ định định nghĩa;
- tìm giới hạn của tổng, tích và thương bằng các quy tắc tính giới hạn, và chỉ ra khi nào các quy tắc đó không áp dụng được;
- dùng định lý kẹp và các tính chất thứ tự của giới hạn;
- phát biểu và chứng minh các giới hạn cơ bản của $r^n$, $\sqrt[n]{c}$, $\sqrt[n]{n}$ và $n^k/r^n$;
- phân biệt một dãy dần tới vô cùng với một dãy chỉ không bị chặn.

## Kiến thức cần có

Bạn cần Chương 1: giá trị tuyệt đối và bất đẳng thức tam giác (@thm:reals-triangle), tính chất Archimedes và hệ quả $1/n < \varepsilon$ với $n$ đủ lớn (@cor:reals-one-over-n), và căn bậc $n$ (@thm:reals-nth-root). Từ F1, bạn cần lượng từ và phủ định của chúng (F1, Chương 2), dãy như một hàm trên tập số tự nhiên (F1, Chương 5), và quy nạp toán học cùng bất đẳng thức Bernoulli và định lý nhị thức (F1, Chương 7).
