---
title: "Mười hai hàm số cần nhận ra ngay khi nhìn thấy"
source: content/S24-precalculus/01-twelve-functions/index.md
source_hash: "7e925741"
translator: agent
reviewed_by: ""
---

@fig:twf-opening cho thấy mười hai đồ thị không có tên. Mỗi đồ thị là đồ thị của một hàm số bạn đã gặp trong S17, S18 hoặc S19: một lũy thừa, một căn, một hàm mũ, một hàm lôgarit, một sóng, một giá trị tuyệt đối hoặc một bậc thang. Bạn có gọi tên được cả mười hai không? Đồ thị nào là đồ thị của $\ln x$, và đồ thị nào là đồ thị của $\cos x$? Một trong mười hai hàm số là hàm mới. Nó tăng từ 0 lên 1 và không bao giờ đạt tới số nào trong hai số đó. Đó là đồ thị nào?

::: figure fig:twf-opening {fig=s24-twf-opening width=0.95}
Mười hai đồ thị trên cùng một khung nhìn, từ $-4$ đến $4$ theo chiều ngang và từ $-2.5$ đến $2.5$ theo chiều dọc. Các vạch chia ở $\pm 2$. Mỗi đồ thị thuộc về một trong mười hai hàm số của chương này.
:::

Người đọc một cuốn sách toán gặp lại mười hai đồ thị này nhiều lần. Một nhà vật lý thấy một sóng sin trên màn hình, và một nhà kinh tế thấy một hàm lôgarit trong một biểu đồ thu nhập. Trước khi một công thức được đọc hết, đồ thị của nó thường được nhìn thấy trước. Chương này tập hợp mười hai hàm số vào một chỗ. Chương liệt kê những đặc điểm phân biệt chúng: tập xác định, tập giá trị, các không điểm, tính đối xứng, các cận và dáng điệu ở rất xa về bên trái và rất xa về bên phải. Ở cuối chương, trong @sec:twf-features, bạn gọi tên mười hai đồ thị của @fig:twf-opening và giải thích vì sao.

::: note {for=teachers}
Chương này là một phần ôn tập có mục đích: nó cố định một danh mục đồ thị mà phần còn lại của cuốn sách dựa vào. @sec:twf-powers xét $x$, $x^2$, $x^3$, $\frac{1}{x}$ và $\sqrt{x}$, với thứ tự của các lũy thừa ở hai phía của 1 và ảnh đối xứng qua đường thẳng $y = x$. @sec:twf-exp-log xét $e^x$ và $\ln x$ như hai ảnh đối xứng của nhau và giới thiệu hàm số mới duy nhất, hàm logistic, với mô hình là một tin đồn. @sec:twf-waves xét $\sin x$ và $\cos x$ theo radian, và chứng minh rằng hàm côsin là một hàm sin được dịch chuyển. @sec:twf-corners-steps xét $|x|$ và hàm phần nguyên, với phép làm tròn và giá tiền theo cân nặng. @sec:twf-features định nghĩa hàm số bị chặn, gọi tên bốn cách một đồ thị có thể kết thúc, và đưa ra một bảng đặc điểm của cả mười hai hàm số. Các lỗi thường gặp là để máy tính ở chế độ độ, lấy phần nguyên của một số âm, khẳng định rằng $\frac{1}{x}$ nghịch biến trên toàn bộ tập xác định của nó, và tin rằng mọi hàm số tăng đều phải tăng không bị chặn. Hãy yêu cầu học sinh phác họa từng đồ thị theo trí nhớ, rồi kiểm tra ba giá trị bằng máy tính.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. phác họa đồ thị của mười hai hàm số cơ bản theo trí nhớ, cùng các điểm đặc biệt của chúng;
2. cho biết tập xác định, tập giá trị và các không điểm của mỗi hàm số trong mười hai hàm số;
3. cho biết hàm số nào chẵn, hàm số nào lẻ và hàm số nào không chẵn không lẻ, và chứng minh điều đó từ công thức;
4. so sánh $x$, $x^2$ và $x^3$ giữa 0 và 1 và khi lớn hơn 1;
5. dùng ảnh đối xứng qua $y = x$ để vẽ $\sqrt{x}$ từ $x^2$, và $\ln x$ từ $e^x$;
6. tính toán với hàm logistic và hàm phần nguyên, và dùng chúng trong các mô hình;
7. xác định một hàm số có bị chặn hay không, và mô tả dáng điệu ở hai đầu của nó;
8. gọi tên một đồ thị từ các đặc điểm của nó.

## Kiến thức cần có

Từ S17, bạn cần [[function-domain|tập xác định]] và [[function-range|tập giá trị]] của một hàm số và [[function-graph|đồ thị]] của nó, các hàm số [[even-function|chẵn]] và [[odd-function|lẻ]], [[absolute-value-function|hàm số giá trị tuyệt đối]], [[floor-function|hàm phần nguyên]], [[inverse-of-function|hàm số ngược]], [[increasing-function|hàm số đồng biến]] và các [[horizontal-asymptote|tiệm cận ngang]] của hàm phân thức. Bạn cũng cần [[end-behaviour|dáng điệu ở hai đầu]] của một đa thức. Từ S18, bạn cần [[number-e|số e]], [[natural-exponential|hàm mũ tự nhiên]] $e^x$ và [[natural-log|lôgarit tự nhiên]] $\ln x$. Từ S19, bạn cần [[unit-circle|đường tròn đơn vị]], góc đo bằng [[radian|radian]], và [[function-period|chu kỳ]] và [[amplitude|biên độ]] của một sóng.
