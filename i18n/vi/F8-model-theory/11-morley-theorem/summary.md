---
title: "Tóm tắt"
source: content/F8-model-theory/11-morley-theorem/summary.md
source_hash: "73dd0582"
translator: agent
reviewed_by: ""
---

- Một mở rộng Skolem có một hàm cho mỗi công thức, nên các cấu trúc con sinh bởi các tập là các cấu trúc con sơ cấp (@lem:mcat-skolem-hull). Một mô hình Ehrenfeucht-Mostowski được sinh bởi một dãy không phân biệt được có kiểu thứ tự cho trước bất kỳ (@thm:mcat-ehrenfeucht-mostowski). Trên một thứ tự tốt, số các kiểu mà nó thực hiện trên mỗi tập đếm được chỉ là đếm được (@thm:mcat-few-types).
- Một lý thuyết đầy đủ trong một ngôn ngữ đếm được và phạm trù ở một cỡ không đếm được nào đó là ω-ổn định (@thm:mcat-omega-stable).
- Trong một lý thuyết ω-ổn định, các kiểu cô lập trù mật trên mỗi tập (@lem:mcat-isolated-dense). Vậy mỗi tập con $A$ của một mô hình có một mô hình nguyên tố trên nó, được dựng theo từng bước với các kiểu cô lập (@thm:mcat-prime-over). Có một mô hình bão hòa ở mỗi cỡ chính quy không đếm được (@thm:mcat-saturated).
- Một cặp Vaught là một mở rộng sơ cấp thực sự mà trong đó một tập định nghĩa được vô hạn nào đó không lớn lên. Nó cho ta một mô hình cỡ $\aleph_1$ có một tập định nghĩa được vô hạn đếm được (@thm:mcat-two-cardinal). Nếu $T$ là ω-ổn định, ta có thể kéo dãn một mô hình như vậy tới mỗi cỡ lớn hơn (@lem:mcat-careful-extension, @thm:mcat-stretch). Vậy một lý thuyết phạm trù ở một cỡ không đếm được nào đó không có cặp Vaught nào (@cor:mcat-no-pair).
- Khi không có cặp Vaught, “có vô hạn” là một điều kiện bậc nhất về các tham số (@prop:mcat-infinity). Nếu $T$ còn là ω-ổn định, thì có một công thức cực tiểu mạnh trên mô hình nguyên tố (@prop:mcat-minimal-formula).
- Số chiều của tập cực tiểu mạnh quyết định mô hình, và trong một mô hình không đếm được, số chiều này là cỡ của mô hình (@lem:mcat-dimension-decides).
- Baldwin và Lachlan: ba tính chất sau tương đương với nhau, đó là phạm trù ở một cỡ không đếm được nào đó; ω-ổn định và không có cặp Vaught nào; phạm trù ở mỗi cỡ không đếm được (@thm:mcat-baldwin-lachlan). Kết quả này chứa định lý Morley (@thm:mcat-morley).
- Một lý thuyết phạm trù ở các cỡ không đếm được có nhiều nhất $\aleph_0$ mô hình đếm được (@cor:mcat-countable-models). Số các mô hình ấy là $1$ hoặc $\aleph_0$ (@thm:mcat-one-or-all, phát biểu không kèm chứng minh). Định lý Shelah là dạng cho các ngôn ngữ lớn hơn (@thm:mcat-shelah, phát biểu không kèm chứng minh).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $I(T, \kappa)$ | số các mô hình cỡ $\kappa$ của $T$, sai khác một đẳng cấu | 11.1 |
| $\mathcal{L}^{\mathrm{Sk}}$ | ngôn ngữ có một hàm Skolem cho mỗi công thức | 11.2 |
| $\langle X \rangle$ | cấu trúc con sinh bởi $X$ trong ngôn ngữ $\mathcal{L}^{\mathrm{Sk}}$ | 11.2 |
| $D(\mathfrak{M}, a')$ | tập cực tiểu mạnh $\varphi(\mathfrak{M}, a')$ trong mô hình $\mathfrak{M}$ | 11.8 |
| $\dim(\mathfrak{M}, a')$ | cỡ của một cơ sở của $D(\mathfrak{M}, a')$ trên $a'$ | 11.8 |
