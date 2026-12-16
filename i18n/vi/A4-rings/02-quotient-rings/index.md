---
title: Vành thương và các định lý đẳng cấu
source: content/A4-rings/02-quotient-rings/index.md
source_hash: "8f0f9a94"
translator: agent
reviewed_by: ""
---

Tô màu mỗi số nguyên Gauss $a + bi$ theo số dư của $a - 2b$ khi chia cho 5. Mặt phẳng được chia thành năm màu (@fig:rquo-opening). Các điểm cùng một màu, là các bội của $2 + i$, tạo thành một lưới vuông nghiêng, và mỗi màu khác là một phép tịnh tiến của lưới đó. Cộng hoặc nhân hai điểm, và màu của kết quả chỉ phụ thuộc vào màu của hai điểm. Vậy năm màu tự tạo thành một vành, và đó là vành $\mathbb{Z}/5$. Vành này là thương của $\mathbb{Z}[i]$ theo iđêan $(2 + i)$.

::: figure fig:rquo-opening {fig=a4-rquo-opening width=0.9}
Các số nguyên Gauss $a + bi$ với $\lvert a \rvert, \lvert b \rvert \le 3$, mỗi số được đánh dấu bằng lớp của nó modulo $2 + i$. Các điểm lớn là các bội của $2 + i$. Hình vuông nét đứt với các đỉnh $0$, $2 + i$, $1 + 3i$ và $-1 + 2i$ chứa đúng một điểm của mỗi lớp. Bên phải: tên của năm lớp.
:::

A3 chia một nhóm cho một nhóm con chuẩn tắc, và A2 chia một không gian vectơ cho một không gian con. Chương này chia một vành cho một iđêan. Các iđêan của Chương 1 chính là các tập con làm cho tích của hai lớp được xác định tốt, và chúng cũng chính là các hạt nhân của các đồng cấu vành.

Hai loại iđêan quan trọng nhất. Một iđêan nguyên tố cho một thương không có ước của không, và một iđêan tối đại cho một trường. Iđêan tối đại tồn tại trong mọi vành có $1$, theo bổ đề Zorn. Mục chính cuối cùng dùng chúng để dựng các trường mới: với một đa thức bất khả quy $f$ trên một trường $F$, thương $F[x]/(f)$ là một trường lớn hơn trong đó $f$ có một nghiệm. Đây là cách các trường có 4, 8, 9 và 25 phần tử xuất hiện, và đó là bước đầu tiên của lý thuyết Galois trong A5. Một gói Go ngắn tính toán trong các trường này, và các chương sau dùng nó.

## Mục tiêu

Học xong chương này, bạn có thể:

- dựng vành thương $R/I$, tính toán trong đó với một tập đại diện, và giải thích vì sao $I$ phải là một iđêan;
- đồng nhất một thương với một vành đã biết bằng định lý đẳng cấu thứ nhất;
- tìm các iđêan của một thương bằng định lý tương ứng, và dùng các định lý đẳng cấu thứ hai và thứ ba;
- quyết định một iđêan có là nguyên tố hay tối đại không qua thương mà nó cho;
- chứng minh sự tồn tại của iđêan tối đại bằng bổ đề Zorn;
- dựng trường $F[x]/(f)$ với một $f$ bất khả quy, viết các bảng của nó, và tìm nghịch đảo bằng thuật toán Euclid mở rộng.

## Kiến thức cần có

Từ Chương 1 bạn cần [[ring|vành]], [[ring-homomorphism|đồng cấu vành]] và [[ring-kernel|hạt nhân]] của chúng, [[ideal|iđêan]] và [[generated-ideal|iđêan sinh bởi các phần tử]], [[zero-divisor|ước của không]] và [[ring-unit|phần tử khả nghịch]]. Từ A3, Chương 3 bạn cần [[quotient-group|nhóm thương]], định lý đẳng cấu thứ nhất cho nhóm và định lý tương ứng. Từ A2 bạn cần [[quotient-space|không gian thương]] (Chương 2), [[zorns-lemma|bổ đề Zorn]] (Chương 1), và phép chia có dư, ước chung lớn nhất và [[irreducible-polynomial|đa thức bất khả quy]] trên một trường (Chương 5). Từ tập sách đi kèm về chứng minh, bạn cần [[equivalence-class|lớp tương đương]] và [[residue-class|lớp đồng dư]].
