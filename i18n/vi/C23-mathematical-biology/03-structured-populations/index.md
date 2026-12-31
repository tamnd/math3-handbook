---
title: Quần thể có cấu trúc
source: content/C23-mathematical-biology/03-structured-populations/index.md
source_hash: "c5b8987b"
translator: agent
reviewed_by: ""
---

Một con bọ cái trong năm tuổi thứ ba và một con bọ mới sinh không như nhau đối với tương lai của quần thể. Con già sẽ đẻ sáu con cái vào năm sau. Con non chỉ có cơ hội một phần sáu để sống được tới lúc đó. Các Chương 1 và 2 mô tả một loài bằng một con số, là cỡ của nó. Chương này chia quần thể thành các lớp theo tuổi hoặc theo giai đoạn, rồi theo dõi một vectơ các cỡ.

Trong thời gian rời rạc, vectơ chuyển động theo một ma trận có các phần tử $\ge 0$, và định lý Perron-Frobenius của A2 quyết định số phận của nó. Trị riêng lớn nhất $\lambda$ là hệ số tăng trưởng, vectơ riêng bên phải của nó cho phân bố ổn định của các lớp, còn vectơ riêng bên trái của nó cho giá trị của mỗi lớp đối với tương lai. Trong thời gian liên tục, số sinh là nghiệm của một phương trình đổi mới, và định lý đổi mới then chốt của P4 cho cùng bức tranh đó với tốc độ $r$. Một môi trường ngẫu nhiên làm đổi câu trả lời: sự tăng trưởng điển hình là trung bình của $\ln \lambda$, chứ không phải $\ln$ của trung bình. @fig:popm-beetle cho thấy con bọ của @sec:popm-opening, với phân bố tuổi không bao giờ ổn định, và cũng con bọ đó sau một thay đổi nhỏ.

::: figure fig:popm-beetle {fig=c23-popm-beetle panels=2 width=1.0}
Tỉ phần của mỗi lớp tuổi của con bọ trong @eq:popm-beetle, xuất phát từ số lượng bằng nhau ở ba lớp tại $t = 0$. (a) Ma trận $L$: các tỉ phần lặp lại sau mỗi ba năm. (b) Ma trận $\tilde L$ của @eq:popm-beetle-two, với một con cái được đẻ ra trong năm thứ hai: các tỉ phần dần tới phân bố ổn định, được vẽ bằng các đường đứt nét.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- dựng ma trận dự phóng của một quần thể có các lớp tuổi hoặc các giai đoạn, và tìm hệ số tăng trưởng của nó từ phương trình Euler-Lotka;
- quyết định khi nào một ma trận Leslie bất khả quy và khi nào nó nguyên thủy, từ các tuổi có sinh đẻ;
- chứng minh rằng $A^t n_0 / \lambda^t \to (v^{\mathsf T} n_0) w$ với một ma trận nguyên thủy, và tìm công thức tường minh của phân bố ổn định $w$ và các giá trị sinh sản $v$ của một ma trận Leslie;
- chứng minh rằng hệ số tăng trưởng $\lambda$ và số $R_0$ con cái tính trên một con mới sinh nằm cùng một phía của $1$, trong thời gian rời rạc cũng như trong thời gian liên tục;
- tính độ nhạy và độ co giãn của $\lambda$ theo từng phần tử, và chứng minh rằng độ co giãn theo tỉ lệ sống sót không tăng theo tuổi;
- chứng minh rằng số sinh của một quần thể có tuổi liên tục tăng như $c \, e^{rt}$, với hằng số lấy từ định lý đổi mới then chốt, và rằng mật độ tuổi dần tới phân bố tuổi ổn định;
- chỉ ra rằng một quần thể quên điểm xuất phát của nó nhờ sự giảm của một entropy tương đối tổng quát;
- tính sự tăng trưởng điển hình của một quần thể qua các năm ngẫu nhiên, và tỉ lệ tốt nhất của số hạt nảy mầm mỗi năm.

## Kiến thức cần có

Từ A2 bạn cần [[spectral-radius|bán kính phổ]] cùng công thức Gelfand, và định lý Perron-Frobenius cho các ma trận [[irreducible-matrix|bất khả quy]] và [[primitive-matrix|nguyên thủy]], cùng [[perron-root|nghiệm Perron]]. Từ P4 bạn cần [[renewal-equation|phương trình đổi mới]], [[directly-riemann-integrable|tính khả tích Riemann trực tiếp]] và [[key-renewal-theorem|định lý đổi mới then chốt]]. Từ N6 bạn cần định lý hội tụ bị trội và tính liên tục của các phép tịnh tiến trong $L^1$. Từ P3 bạn cần [[kolmogorov-strong-law|luật mạnh số lớn]]. Mục 2.6 của N9 cho phương trình McKendrick của một mật độ theo tuổi, và Chương 1 cho [[per-capita-growth-rate|tốc độ tăng trưởng bình quân đầu cá thể]].
