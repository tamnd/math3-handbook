---
title: Mô hình SIR
source: content/C23-mathematical-biology/04-sir-model/index.md
source_hash: "de085bbd"
translator: agent
reviewed_by: ""
---

Một bệnh lây nhiễm đến một thị trấn mà ở đó chưa ai có miễn dịch. Lúc đầu mỗi ca bệnh lây cho hai người khác, và số ca tăng lên. Một phỏng đoán đầu tiên nói rằng dịch bệnh kết thúc khi một nửa thị trấn đã có miễn dịch. Mô hình SIR nói rằng cuối cùng khoảng bốn trong năm người bị nhiễm. Chương này giải thích sự khác nhau đó, và nó theo dõi một con số, $R_0$, qua các mô hình ngày càng sát thực tế hơn.

Dịch bệnh ngừng tăng khi tỉ phần $1 - 1/R_0$ đã có miễn dịch, nhưng những người đang nhiễm vào lúc đó vẫn lây cho người khác. Vậy quy mô cuối cùng $z$ vượt qua mức này, và với những người như nhau, nó là nghiệm của $1 - z = e^{-R_0 z}$. Cùng phương trình đó đúng với mọi phân phối của thời gian lây nhiễm, nên quy mô cuối cùng phụ thuộc vào $R_0$ chứ không phụ thuộc vào nhịp thời gian. Tốc độ tăng trưởng lúc đầu thì phụ thuộc cả vào nhịp thời gian, và hai phân phối có cùng tốc độ tăng trưởng cho hai giá trị của $R_0$. Khi có sinh đẻ, bệnh có thể ở lại mãi, tại một mức mà mô hình đạt tới qua các dao động tắt dần. Khi có nhiều loại người đang nhiễm, $R_0$ là bán kính phổ của ma trận thế hệ kế tiếp, và ngưỡng $1$ suy ra từ định lý Perron-Frobenius. Những người không như nhau lại làm đổi câu trả lời thêm một lần nữa: dịch bệnh lây nhiễm trước hết cho những người năng động nhất, và nó dừng ở một mức thấp hơn. @fig:sirm-overview cho thấy quy mô cuối cùng của ba thị trấn có cùng $R_0$.

::: figure fig:sirm-overview {fig=c23-sirm-overview width=0.7}
Quy mô cuối cùng theo $R_0$ của ba thị trấn. Với những người như nhau, nó tuân theo $1 - z = e^{-R_0 z}$. Với hai nửa có các mức hoạt động $2$ và $1$, nó tuân theo @ex:sirm-two-groups. Với một phân phối gamma của độ dễ nhiễm có phương sai $1$, quy mô cuối cùng là $1 - 1/R_0$ (nét đứt).
:::

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh rằng mô hình SIR có một đỉnh khi và chỉ khi $R_0 s_0 > 1$, và tìm đỉnh cùng quy mô cuối cùng từ tích phân đầu của nó;
- giải thích sự vượt ngưỡng của một dịch bệnh qua mức $1 - 1/R_0$, và vì sao một biện pháp kết thúc quá sớm thu được ít lợi ích;
- chứng minh rằng mô hình của Kermack và McKendrick, với mọi phân phối của thời gian lây nhiễm, có cùng hệ thức quy mô cuối cùng;
- tìm $R_0$ từ tốc độ tăng trưởng và phân phối của khoảng thế hệ, và chứng minh rằng $1 < R_0 < e^{r T_g}$;
- chứng minh bằng một hàm Lyapunov rằng một điểm cân bằng lưu hành hút mọi nghiệm có lây nhiễm, và tìm chu kỳ của các dao động gần nó;
- tính $R_0$ như bán kính phổ của một ma trận thế hệ kế tiếp, và chứng minh rằng $R_0 = 1$ là ngưỡng của sự tăng trưởng;
- chứng minh rằng quy mô cuối cùng theo nhóm là nghiệm duy nhất của một hệ phương trình, và tính nó;
- tính ngưỡng miễn dịch cộng đồng của một vắc-xin, và chứng minh rằng độ dễ nhiễm không đồng đều làm giảm mức mà tại đó một dịch bệnh dừng tăng, và làm giảm quy mô cuối cùng của nó.

## Kiến thức cần có

Từ N4 bạn cần [[sir-model|mô hình SIR]] cùng tích phân đầu của nó, [[linearization|phép tuyến tính hóa]] tại một điểm cân bằng, và các [[lyapunov-function|hàm Lyapunov]] cùng nguyên lý bất biến LaSalle. Từ A2 bạn cần [[spectral-radius|bán kính phổ]] cùng công thức Gelfand, và định lý Perron-Frobenius cho các ma trận [[irreducible-matrix|bất khả quy]]. Từ P4 bạn cần [[renewal-equation|phương trình đổi mới]] và [[key-renewal-theorem|định lý đổi mới then chốt]], cùng [[basic-reproduction-number|số sinh sản cơ bản]] của một quá trình phân nhánh. Từ N6 bạn cần định lý [[dominated-convergence-theorem|hội tụ bị trội]] và [[jensen-inequality-measure|bất đẳng thức Jensen]], và từ P1 bạn cần [[gamma-distribution|phân phối gamma]]. Mục 3.4 cho phép so sánh các bán kính phổ và ma trận thế hệ kế tiếp của một quần thể.
