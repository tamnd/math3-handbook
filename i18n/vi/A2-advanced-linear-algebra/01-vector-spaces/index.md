---
title: Không gian vectơ trên một trường
source: content/A2-advanced-linear-algebra/01-vector-spaces/index.md
source_hash: "40081f4d"
translator: agent
reviewed_by: ""
---

Mặt phẳng trên trường $\mathbb{F}_3$ có chín điểm. Mỗi tọa độ là 0, 1 hoặc 2, và phép tính là phép tính trên các số dư khi chia cho 3. Một đường thẳng qua gốc tọa độ là tập các bội $t(a, b)$ của một vectơ khác không, nên nó có ba điểm. @fig:fld-opening cho thấy bốn đường thẳng của mặt phẳng này đi qua gốc tọa độ. Trông chúng như bị gãy, vì một đường thẳng rời hình vuông ở một cạnh rồi quay lại ở cạnh đối diện. Nhưng mỗi đường là một không gian con theo nghĩa của A1: nó chứa $0$, và nó đóng với phép cộng và phép nhân với vô hướng.

::: figure fig:fld-opening {fig=a2-fld-opening width=0.95}
Mặt phẳng trên $\mathbb{F}_3$. (a) Chín điểm và bốn đường thẳng qua gốc tọa độ, là tập các bội của $(1, 0)$, $(0, 1)$, $(1, 1)$ và $(1, 2)$. Đường thẳng của $(1, 2)$ được vẽ thành hai đoạn, vì nó rời hình vuông rồi quay lại. (b) Đường thẳng thực $y = 2x$ đi qua $(0, 0)$, $(1, 2)$ và $(2, 4)$; theo modulo 3, điểm $(2, 4)$ trở thành $(2, 1)$, điểm thứ ba của đường thẳng của $(1, 2)$ trên $\mathbb{F}_3$.
:::

A1 chỉ dùng các trường khác $\mathbb{R}$ ở Mục 4.7, cho một mã trên $\mathbb{F}_2$. Tập sách này làm việc trên một trường bất kỳ ngay từ đầu, và phần lớn A1 chuyển sang mà không cần thay đổi gì. Có hai điều mới. Một trường hữu hạn cho các không gian hữu hạn, nên ta có thể đếm vectơ, đường thẳng và không gian con. Và một không gian có thể không có cơ sở hữu hạn, như không gian các đa thức và không gian các dãy số. Khi đó một cơ sở cần đến các họ vô hạn, và sự tồn tại của nó cần đến một tiên đề của lý thuyết tập hợp, bổ đề Zorn.

Trước hết chương này xây dựng các trường hữu hạn $\mathbb{F}_p$ và đặc số của một trường. Sau đó chương mở rộng tính độc lập tuyến tính và cơ sở cho các họ được đánh chỉ số bởi một tập bất kỳ, dùng bổ đề Zorn chứng minh rằng mọi không gian đều có cơ sở, và chỉ ra rằng hai cơ sở bất kỳ có cùng lực lượng. Hai mục cuối gộp các ánh xạ tuyến tính từ $V$ vào $W$ thành một không gian, và cho phép đổi trường. Khi đó $\mathbb{C}^n$ là một không gian trên $\mathbb{R}$ có số chiều $2n$, và một trường hữu hạn có số phần tử là một lũy thừa của một số nguyên tố.

## Mục tiêu

Học xong chương này, bạn có thể:

- tính toán trong $\mathbb{F}_p$, tìm nghịch đảo bằng thuật toán Euclid mở rộng, và chứng minh rằng $\mathbb{Z}/n\mathbb{Z}$ là một trường khi và chỉ khi $n$ là số nguyên tố;
- tìm đặc số và trường nguyên tố của một trường;
- giải hệ phương trình tuyến tính và tìm hạng trên $\mathbb{F}_p$ và trên $\mathbb{Q}$, và giải thích vì sao hạng của một ma trận các số nguyên có thể phụ thuộc vào trường;
- làm việc với các họ vectơ được đánh chỉ số bởi một tập vô hạn, và với các tổ hợp có giá hữu hạn;
- phát biểu bổ đề Zorn và dùng nó để chứng minh rằng mọi không gian vectơ đều có cơ sở;
- chứng minh rằng hai cơ sở của một không gian có cùng lực lượng, và chỉ ra rằng $\mathbb{R}$ có số chiều không đếm được trên $\mathbb{Q}$;
- đếm các không gian con có số chiều $k$ trong $\mathbb{F}_q^n$;
- trang bị cho $\operatorname{Hom}(V, W)$ cấu trúc không gian vectơ và tìm số chiều của nó;
- đổi trường vô hướng, và dùng công thức tháp để đếm số phần tử của một trường hữu hạn.

## Kiến thức cần có

Từ A1 bạn cần [[vector-space|không gian vectơ]] và [[subspace|không gian con]] (Chương 4), định nghĩa [[field|trường]] và trường $\mathbb{F}_2$ (Mục 4.7), [[linear-independence|tính độc lập tuyến tính]], [[basis|cơ sở]] và [[dimension|số chiều]] (Chương 5), và [[linear-map|ánh xạ tuyến tính]] cùng [[matrix-of-map|ma trận]] của chúng (Chương 6). Từ tập sách đi kèm về chứng minh, bạn cần [[congruence>|đồng dư]] và [[bezout-identity>|đẳng thức Bézout]] (Chương 8 và 9), [[indexed-family>|họ được đánh chỉ số]], [[partial-order>|thứ tự bộ phận]] và [[maximal-element>|phần tử tối đại]] (Chương 6), và [[countable-set>|tập đếm được]] cùng [[cardinality>|lực lượng]] (Chương 10).
