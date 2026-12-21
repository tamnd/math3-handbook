---
title: "Ghi chú"
source: content/A7-commutative-algebra/02-localization/notes.md
source_hash: "b26840d6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Krull xây dựng lý thuyết số chiều trên các vành Noether có một iđêan tối đại duy nhất, mà ông gọi là Stellenringe, “vành của một vị trí” [@krull1938]. Chevalley đặt cho chúng tên tiếng Anh là local ring và nghiên cứu tôpô do các lũy thừa của iđêan tối đại xác định [@chevalley1943]. Zariski và Samuel nghiên cứu các vành thương và mối liên hệ giữa các iđêan của hai vành [@zariskisamuel1958]. Chính điều kiện $u(at - bs) = 0$ của @eq:lclz-equivalence làm cho phép dựng chạy được khi có ước của không.

## Đi tiếp từ đây

Chương 4 dùng phép địa phương hóa để tách các thành phần nguyên sơ của một iđêan. Chương 5 chứng minh rằng tính đóng nguyên là địa phương đối với miền nguyên, và Chương 7 chặn $\dim A_{\mathfrak{p}}$ bởi số phần tử sinh của một iđêan. Các Chương 8 đến 11 nghiên cứu vành địa phương: bổ sung đầy đủ của chúng, số chiều của chúng và các vành chính quy. Chương 10 chứng minh rằng các iđêan của một miền Dedekind là tự do địa phương, và Chương 12 chứng minh rằng tính phẳng là địa phương.

Trong Mathlib [@mathlib2026], địa phương hóa là `Localization`, với vị từ `IsLocalization` và ánh xạ `IsLocalization.lift` của @thm:lclz-universal. Các trường hợp của @sec:lclz-examples là `Localization.Away` và `Localization.AtPrime`, và @prop:lclz-local là `Localization.AtPrime.isLocalRing`. @thm:lclz-prime-correspondence là `IsLocalization.orderIsoOfPrime` cùng với `IsLocalization.isPrime_iff_isPrime_disjoint`. @prop:lclz-height là `IsLocalization.AtPrime.ringKrullDim_eq_height`, và @prop:lclz-noetherian là `IsLocalization.isNoetherianRing`. Các môđun là `LocalizedModule` và `IsLocalizedModule`. @prop:lclz-exact-local là `Module.eq_zero_of_localization_maximal` cùng với `injective_of_localized_maximal`, `surjective_of_localized_maximal` và `exact_of_localized_maximal`. Linh hóa tử là `Module.annihilator`, giá là `Module.support`, và @thm:lclz-support là `Module.support_eq_zeroLocus`. @prop:lclz-fitting-generators chưa có trong Mathlib dưới dạng này.

## Sách khác

[@atiyahmacdonald1969, Chapter 3] trình bày vành và môđun các thương, các tính chất địa phương và các iđêan nguyên tố của một địa phương hóa, cùng với giá trong phần bài tập. [@eisenbud1995, Chapter 2] phát triển phép địa phương hóa với hình học của phổ trong tầm nhìn. [@matsumura1986, Section 4] trình bày phép địa phương hóa cùng với giá và phổ.
