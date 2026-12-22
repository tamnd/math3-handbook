---
title: Bom rơi xuống London và động đất
source: content/P4-stochastic-processes/05-poisson-processes/01-ppp-opening.md
source_hash: "a5bd9145"
translator: agent
reviewed_by: ""
---

Giả sử $537$ quả bom rơi tại các điểm độc lập, mỗi điểm có phân phối đều trên vùng của Clarke. Khi đó số lần trúng trong một ô vuông cố định có phân phối $\operatorname{Bin}(537, 1/576)$, rất gần với $\operatorname{Poisson}(0.9323)$ (P1, @thm:poisson-limit). Điều này giải thích bảng số liệu, nhưng mô hình có một khiếm khuyết. Các số đếm trong hai vùng rời nhau không độc lập: nếu cả $537$ quả bom rơi ở phía tây thì không quả nào rơi ở phía đông. Với hai vùng chiếm các tỉ phần $p$ và $q$ của diện tích, hiệp phương sai của hai số đếm là $-537 pq$.

Sự phụ thuộc này đến từ tổng số cố định. Ta cho tổng số cũng ngẫu nhiên, với một phân phối Poisson. Hàm Go `Sample` rút một số $\kappa$ điểm từ $\operatorname{Poisson}(50)$ và đặt $\kappa$ điểm đều độc lập vào hình vuông đơn vị. Trong $10^4$ lần chạy với hạt giống $1$, số điểm có trung bình $49.96$ và phương sai $49.58$. Hiệp phương sai của các số đếm trong dải $x < 0.3$ và trong phần còn lại là $0.06$. Với đúng $50$ điểm, nó sẽ là $-50 \cdot 0.3 \cdot 0.7 = -10.5$. Vậy một tổng số Poisson dường như làm cho các số đếm độc lập. @sec:ppp-poisson chứng minh điều đó, và @fig:ppp-plane cho thấy một lần chạy.

## Các điểm trong thời gian

Danh mục của Cục Khảo sát Địa chất Hoa Kỳ có $457$ trận động đất với độ lớn từ $7$ trở lên trong các năm từ $1990$ đến $2019$ [@usgs2026]. Tức là khoảng $457/30 \approx 15.23$ trận mỗi năm. @fig:ppp-earthquakes biểu diễn chúng trên một trục thời gian, cùng với số đếm của từng năm, từ $7$ trong năm $2017$ đến $24$ trong năm $2010$.

::: figure fig:ppp-earthquakes {fig=p4-ppp-earthquakes width=1.0 panels=2}
Toàn bộ $457$ trận động đất với độ lớn từ $7$ trở lên trong các năm từ $1990$ đến $2019$. (a) Mỗi trận động đất là một vạch tại thời điểm của nó. (b) Số trận trong mỗi năm, với trung bình $15.23$ vẽ nét đứt.
:::

::: example ex:ppp-quiet-months (Những tháng không có động đất lớn)
Ta mô hình hóa các thời điểm bằng một quá trình Poisson cường độ $15.23$ trận mỗi năm (@def:mkv-poisson-process). Một tháng là một phần mười hai của năm, nên số trận động đất trong một tháng có trung bình $457/360 \approx 1.269$. Xác suất của một tháng yên tĩnh là $e^{-1.269} = 0.2810$. Trong $360$ tháng, ta kỳ vọng có $360 \cdot 0.2810 = 101.2$ tháng yên tĩnh, và danh mục có $108$ tháng.

Trong mô hình, số tháng yên tĩnh có phân phối nhị thức với độ lệch chuẩn $\sqrt{360 \cdot 0.281 \cdot 0.719} = 8.5$, lớn hơn hiệu $6.8$. Cường độ được lấy từ chính dữ liệu đó, nên sự phù hợp này chỉ là một bằng chứng yếu. Mục cuối cùng đưa ra một kiểm định chính thức.
:::

Bom là các điểm trong mặt phẳng, còn động đất là các điểm trong thời gian. Một trận động đất còn có một vị trí trên mặt cầu và một độ lớn, nên nó là một điểm của một không gian lớn hơn. Một định nghĩa duy nhất nên bao quát mọi trường hợp này. @fig:ppp-map trình bày kế hoạch của chương.

::: figure fig:ppp-map {fig=p4-ppp-map width=1.0}
Các mục của chương. Một mũi tên chỉ một chỗ dùng chính của một mục trong một mục khác, không phải mọi chỗ dùng.
:::

::: check chk:ppp-opening
1. Với $n$ điểm đều độc lập, gọi $N(A)$ và $N(B)$ là các số đếm trong hai vùng rời nhau chiếm các tỉ phần $p$ và $q$. Hãy chứng tỏ rằng $\operatorname{Cov}(N(A), N(B)) = -npq$.
2. Trong mô hình của @ex:ppp-quiet-months, xác suất có ít nhất hai trận động đất trong một tháng là bao nhiêu?
3. Mỗi ô trong $576$ ô vuông của Clarke có số đếm trung bình $0.9323$. Mô hình cho trung bình bao nhiêu với số lần trúng trong một vùng rộng một kilômét vuông?
:::
