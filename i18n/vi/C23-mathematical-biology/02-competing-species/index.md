---
title: Cạnh tranh và săn mồi
source: content/C23-mathematical-biology/02-competing-species/index.md
source_hash: "aa0b1099"
translator: agent
reviewed_by: ""
---

Năm 1934, Gause nuôi hai loài Paramecium trong những ống nhỏ, trước hết mỗi loài riêng một mình, rồi cả hai loài chung với nhau. Khi sống riêng, mỗi loài ổn định ở một cỡ không đổi. Khi sống chung, một trong hai loài chết hết. Chương này hỏi khi nào hai hay nhiều loài có thể cùng tồn tại, và khi nào một trong các loài phải thua.

Chương ghép cỡ của nhiều loài với nhau, nên đường pha của Chương 1 trở thành một mặt phẳng pha, và về sau thành một không gian ba chiều hay nhiều chiều hơn. Mỗi mô hình có vài con số quyết định số phận của nó. Với hai loài cạnh tranh, đó là hai số $a$ và $b$; chúng đo mức mỗi loài gây hại cho loài kia, so với mức hại mà loài ấy gây cho chính nó. Với các loài dùng chung thức ăn, đó là số loại thức ăn. Với một vật săn mồi có thể no, đó là vị trí của cỡ con mồi hòa vốn $\hat x$ so với sức chứa $K$ và với $(K - 1)/2$. Với ba loài cạnh tranh theo một vòng tròn, đó là tổng $\alpha + \beta$. @fig:lvco-four-cases cho thấy bốn kết cục của sự cạnh tranh giữa hai loài.

::: figure fig:lvco-four-cases {fig=c23-lvco-four-cases panels=4 width=1.0}
Bốn trường hợp của @ex:lvco-four-cases với $\rho = 1$. Hai đường thẳng là các tập mà trên đó $x' = 0$ và $y' = 0$, còn các đường cong là các nghiệm. (a) $a = 0.5$, $b = 1.5$: loài thứ nhất thắng. (b) $a = 1.5$, $b = 0.5$: loài thứ hai thắng. (c) $a = b = 0.5$: cả hai loài cùng tồn tại tại $E$. (d) $a = b = 1.5$: đường chéo qua điểm yên ngựa $E$ chia các điểm xuất phát thành hai phần.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- tìm bốn kết cục của sự cạnh tranh giữa hai loài từ hai số $a$ và $b$, và chứng minh kết cục nào xảy ra với mỗi điểm xuất phát dương;
- chứng minh rằng mọi nghiệm của một hệ cạnh tranh hay hệ hợp tác trên mặt phẳng đều đơn điệu từ một thời điểm trở đi, và dùng điều này để loại trừ các quỹ đạo tuần hoàn;
- chứng minh rằng $n$ loài dùng chung ít hơn $n$ tài nguyên theo cách tuyến tính thì không thể cùng tồn tại lâu dài nếu chúng bị chặn, với hầu hết mọi cách chọn các tốc độ chết;
- tìm loài thắng trên một tài nguyên từ mức hòa vốn của nó;
- chứng minh rằng một hệ dạng Lotka-Volterra không có điểm cân bằng trong thì không có điểm giới hạn dương;
- chứng minh rằng các trung bình theo thời gian của một nghiệm nằm giữa hai cận dương dần tới điểm cân bằng trong khi ma trận $A$ của hệ khả nghịch;
- dựng hàm Lyapunov $\sum w_i (x_i - x_i^* - x_i^* \ln(x_i/x_i^*))$ và dùng nó cho các loài cạnh tranh và cho một vật săn mồi cùng con mồi của nó;
- cho bức tranh đầy đủ của mô hình vật săn mồi của Rosenzweig và MacArthur, với hàm Dulac cho trường hợp ổn định và định lý Poincaré-Bendixson cho chu trình, và giải thích nghịch lý làm giàu;
- theo dõi ba loài cạnh tranh theo một vòng tròn tới điểm cân bằng trong, tới một quỹ đạo đóng, hay tới một chu trình dị luân với các thời gian chờ ngày càng dài.

## Kiến thức cần có

Từ N4 bạn cần các [[omega-limit-set|tập giới hạn]] của một nghiệm, các [[lyapunov-function|hàm Lyapunov]] cùng nguyên lý LaSalle, phép tuyến tính hóa tại một [[equilibrium-point|điểm cân bằng]] và [[stable-manifold|đường cong ổn định]] của một điểm yên ngựa, các [[dulac-function|hàm Dulac]] của mặt phẳng pha, và định lý Poincaré-Bendixson. [[lotka-volterra-system|Hệ Lotka-Volterra]] của một vật săn mồi và con mồi của nó trong N4 là ví dụ đầu tiên. Từ N7 bạn cần dạng tách của [[hahn-banach-separation|định lý Hahn-Banach]], và chỉ trong $\mathbb{R}^n$. Từ N2 bạn cần định lý Green ở dạng thông lượng. Chương 1 cho [[logistic-equation|phương trình logistic]] và [[carrying-capacity|sức chứa]].
