---
title: "Phép thử và việc học"
source: content/D9-boolean-functions/05-testing-and-learning/index.md
source_hash: "f502efa3"
translator: agent
reviewed_by: ""
---

Một bảng giá trị có thể quá dài để đọc hết. Chương này hỏi: một vài giá trị ngẫu nhiên của một hàm Boole cho ta biết gì về cả hàm? Hai bài toán dùng các hệ số Fourier theo cách này. Một phép thử đọc một vài giá trị ngẫu nhiên, rồi chấp nhận hoặc bác bỏ. Khi ta lặp lại phép thử, nó cho biết, với một xác suất sai nhỏ, hàm đó là một hàm chẵn lẻ, hay một hàm độc tài, hay xa tất cả các hàm đó. Một thuật toán học thấy các đầu vào ngẫu nhiên cùng với giá trị của chúng, và nó phải đoán giá trị tại một đầu vào mới. Cả hai bài toán đều trở thành việc ước lượng các hệ số, và cả hai đều thành công khi trọng lượng Fourier nằm trên ít tập.

::: figure fig:tlrn-three-points {fig=d9-tlrn-three-points width=0.55}
Hình lập phương $\{-1, 1\}^3$ với ba điểm được đánh dấu: $x = (1, -1, -1)$, $y = (-1, -1, 1)$ và tích của chúng $xy = (-1, 1, -1)$. Phép thử của Blum, Luby và Rubinfeld đọc $f$ tại ba điểm này và chấp nhận khi tích của ba giá trị bằng $1$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tính xác suất để phép thử của Blum, Luby và Rubinfeld chấp nhận một hàm, và chứng minh rằng một hàm qua phép thử với xác suất $1 - \delta$ có khoảng cách nhiều nhất là $\delta$ tới một hàm chẵn lẻ;
- sửa một bảng gần một hàm chẵn lẻ tại một điểm bất kỳ, và ghép hai phép thử thành một phép thử cho các hàm độc tài;
- chứng minh rằng một hàm tập trung ở các bậc thấp, từ tổng độ ảnh hưởng của nó, từ độ nhạy với nhiễu của nó hoặc từ một cây quyết định;
- học một lớp hàm tập trung ở các bậc thấp bằng thuật toán bậc thấp, và nêu số ví dụ cần dùng với các hằng số tường minh;
- tìm tất cả các hệ số Fourier lớn của một hàm bằng các câu hỏi, qua phép tìm kiếm của Goldreich và Levin, và học các cây quyết định theo cách này;
- giải thích vì sao hàm chẵn lẻ của nhiều bit là khó với các phương pháp này.

## Kiến thức cần có

Bạn cần Chương 1: [[fourier-expansion-cube|khai triển Fourier]] (@thm:wcub-expansion), đẳng thức Parseval (@thm:wcub-parseval), liên hệ giữa tương quan và khoảng cách (@prop:wcub-distance), các [[fourier-weight|trọng lượng Fourier]] (@def:wcub-weight), [[convolution-on-cube|tích chập]] (@prop:wcub-convolution) và các hệ số của một [[random-restriction|hạn chế]] (@prop:wcub-restriction). Bạn cần Chương 2: [[total-influence|tổng độ ảnh hưởng]] và công thức của nó theo các hệ số (@prop:infl-fourier), và cận cho các hàm tăng (@thm:infl-majority). Bạn cần Chương 3: các [[boolean-decision-tree|cây quyết định]] (@def:dsen-tree). Bạn cần Chương 4: toán tử nhiễu, độ ổn định với nhiễu và độ nhạy với nhiễu (@def:nstb-noise-operator, @prop:nstb-stability), cuộc bầu cử có ba ứng viên (@thm:nstb-kalai), các nửa không gian (@def:nstb-halfspace) và định lý Peres cho chúng (@thm:nstb-peres). Về xác suất, bạn cần bất đẳng thức Hoeffding (@thm:hoeffding), bất đẳng thức Markov (@thm:markov-inequality), bất đẳng thức Jensen (@thm:jensen) và cận hợp.
