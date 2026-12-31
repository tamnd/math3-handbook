---
title: "Phản hồi và bài toán điều khiển"
source: content/C24-control-theory/01-feedback/index.md
source_hash: "b6857740"
translator: agent
reviewed_by: ""
---

Một cây chổi dựng trên bàn tay đổ xuống trong khoảng hai giây, nhưng một đứa trẻ vẫn giữ được nó thẳng đứng, vì đứa trẻ nhìn vào nó. @fig:fbck-loop vẽ vòng này: phép đo đưa trạng thái trở lại bộ điều khiển. Chương này làm cho vòng đó chính xác. Chương định nghĩa các hệ điều khiển với các điều khiển đo được, và chứng minh rằng nghiệm của các hệ đó tồn tại và phụ thuộc trơn vào điều khiển. Chương chỉ ra vì sao một luật điều khiển dùng trạng thái làm được điều mà không kế hoạch lập sẵn nào làm được. Sau đó chương quyết định khi nào mọi nghiệm của một đa thức nằm trong nửa mặt phẳng trái, và kết thúc với hai điều mà không bộ điều khiển nào làm được.

::: figure fig:fbck-loop {fig=c24-fbck-loop width=0.8}
Một vòng kín. Đối tượng điều khiển nhận điều khiển $u$ và nhiễu tác động $d$, và cho ra trạng thái $x$. Phép đo đưa $x$ trở lại bộ điều khiển, và bộ điều khiển đặt $u$.
:::

## Mục tiêu

Sau chương này bạn có thể:

- viết một hệ cơ học hay một hệ vật lý ở dạng $x' = f(x, u)$, tuyến tính hóa nó tại một điểm cân bằng và lấy mẫu nó với bước $h$;
- chứng minh rằng một điều khiển đo được và bị chặn cho đúng một nghiệm cực đại, và tính đạo hàm của ánh xạ điểm cuối;
- quyết định khi nào phản hồi tỉ lệ và phản hồi tích phân khử được một nhiễu tác động hằng;
- kiểm tra một đa thức thực có phải là đa thức Hurwitz hay không, bằng bước Routh hoặc bằng các định thức con Hurwitz;
- chỉ ra rằng một cận cho điều khiển hay một độ trễ trong vòng giới hạn điều mà phản hồi làm được.

## Kiến thức cần có

Từ N4 bạn cần các hệ tuyến tính và hàm mũ ma trận (@prop:lsys-exp-derivative, @thm:lsys-order-n-basis), sự tồn tại và tính duy nhất, và bất đẳng thức Grönwall (@thm:dep-gronwall). Từ N3 bạn cần định lý điểm bất động Banach (@thm:cmap-banach), đạo hàm trong không gian Banach cùng với bất đẳng thức giá trị trung bình và quy tắc dây chuyền (@def:bder-c1, @thm:bder-mean-value, @thm:bder-chain-rule), và định lý hàm ẩn (@thm:bder-implicit-function). Từ N6 bạn cần các hàm đo được (@prop:mfn-composition) và định lý cơ bản của giải tích cho tích phân Lebesgue (@thm:ldiff-ftc). Từ A1 bạn cần các trị riêng và đa thức đặc trưng.

Ta viết $|x|$ cho chuẩn Euclid của một vectơ và $\lVert M \rVert$ cho chuẩn toán tử của một ma trận.
