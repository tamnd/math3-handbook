---
title: Ghi chú
source: content/A6-modules/09-length-krull-schmidt/notes.md
source_hash: "00b05754"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1911, Remak chứng minh rằng phân tích một nhóm hữu hạn thành tích trực tiếp của các nhóm không phân tích được là duy nhất sai khác một đẳng cấu [@remak1911]. Năm 1925, Krull mở rộng kết quả này cho các nhóm abel có toán tử thỏa mãn cả hai điều kiện dây chuyền, tức là các môđun có độ dài hữu hạn theo ngôn ngữ của chương này [@krull1925]. Năm 1928, Schmidt đưa ra một chứng minh cho các nhóm có toán tử không nhất thiết abel [@schmidt1928]. Noether đã dùng điều kiện dây chuyền tăng cho các iđêan vào năm 1921 [@noether1921], và các điều kiện dây chuyền trở thành khung của lý thuyết.

Năm 1933, Fitting chứng minh bổ đề của @thm:flen-fitting, trong công trình nghiên cứu các vành tự đồng cấu của nhóm [@fitting1933]. Năm 1950, Azumaya nhận ra rằng chứng minh tính duy nhất chỉ cần các vành tự đồng cấu của các hạng tử là vành địa phương, và ông chứng minh định lý ở dạng đó cho các tổng trực tiếp với số hạng tử bất kỳ [@azumaya1950].

## Đi tiếp từ đây

Chương 10 nghiên cứu các môđun đơn và nửa đơn, tức là các môđun mà dãy hợp thành của chúng chẻ ra. Chương 11 dùng độ dài của một vành như một môđun trên chính nó để chứng minh định lý Artin-Wedderburn, và Chương 12 chứng minh rằng một vành Artin trái là vành Noether trái. Trong A7, độ dài của các môđun trên một vành địa phương Noether đo các bội, và các vành Artin là các vành có chiều bằng không. A8 phân tích các biểu diễn của một nhóm hữu hạn. Khi đặc số của trường chia hết cấp của nhóm, các hạng tử không phân tích được nhưng không phải lúc nào cũng đơn, và @thm:flen-krull-schmidt vẫn bảo đảm chúng là duy nhất.

Trong Mathlib [@mathlib2026], `IsArtinian` là @def:flen-artinian-module và `IsNoetherian` là điều kiện Noether. `Module.length` là @def:flen-length, với giá trị trong $\mathbb{N} \cup \{\infty\}$, và `isFiniteLength_iff_isNoetherian_isArtinian` là @thm:flen-finite-length, cho vị từ `IsFiniteLength`. `Module.length_eq_add_of_exact` là @thm:flen-length-additive. `CompositionSeries.jordan_holder` là @thm:flen-jordan-holder, cho mỗi dàn có cấu trúc `JordanHolderLattice`. `LinearMap.eventually_isCompl_ker_pow_range_pow` là @thm:flen-fitting, và `IsLocalRing` là @def:flen-local-ring ở dạng của phần 1 của @exr:flen-local-one-minus. Chúng tôi không tìm thấy định lý Krull-Schmidt trong phiên bản Mathlib này, nên @thm:flen-krull-schmidt là mới ở đó.

## Sách khác

[@lam2001, Section 19] trình bày vành địa phương, bổ đề Fitting và định lý Krull-Schmidt-Azumaya. [@andersonfuller1992, Chapter 3] trình bày các điều kiện dây chuyền, độ dài và phân tích của môđun.
