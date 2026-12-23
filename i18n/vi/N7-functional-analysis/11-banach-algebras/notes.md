---
title: "Ghi chú"
source: content/N7-functional-analysis/11-banach-algebras/notes.md
source_hash: "4bc638ff"
translator: agent
reviewed_by: ""
---

## Lịch sử

Wiener chứng minh bổ đề của Mục 11.1 trong chuyên khảo của ông về các định lý Tauber, bằng các nghịch đảo địa phương và một phân hoạch đơn vị [@wiener1932]. Cùng chuyên khảo đó chứng minh định lý Tauber của ông cho $L^1(\mathbb{R})$ và suy ra định lý số nguyên tố từ nó. Stone đã chứng minh định lý về các đại số trù mật của các hàm liên tục năm 1937 [@stone1937]. Chương 7 đã dùng chứng minh của de Branges bằng các điểm cực biên [@debranges1959].

Bài báo năm 1941 của Gelfand đặt nền móng cho lý thuyết các vành định chuẩn [@gelfand1941]. Bài báo chứng minh rằng mỗi phổ đều khác rỗng, công thức cho bán kính phổ, và biểu diễn một vành giao hoán bằng các hàm trên các iđêan tối đại của nó. Cùng năm đó, Gelfand dùng lý thuyết này cho chứng minh ngắn của bổ đề Wiener. @exr:gelf-gelfand1941 đi theo nghiên cứu của bài báo về căn. Năm 1943, Gelfand và Naimark chứng minh rằng một C*-đại số giao hoán là một $C(K)$, và họ nhúng các C*-đại số vào $B(H)$ dưới một số điều kiện bổ sung [@gelfandnaimark1943]. @exr:gelf-gelfandnaimark1943 đi theo phép nhúng của họ. Về sau Rickart chứng minh công thức Gelfand mà không cần lý thuyết hàm biến phức [@rickart1958].

## Đi tiếp từ đây

N12 chứng minh định lý phổ cho các toán tử tự liên hợp bị chặn và sau đó cho các toán tử tự liên hợp không bị chặn. Với một toán tử bị chặn, N12 mở rộng phép tính hàm của Mục 11.6 cho các hàm Borel bị chặn. N8 nghiên cứu biến đổi Fourier trên $L^1(\mathbb{R})$ và xây dựng đối ngẫu Pontryagin của các nhóm abel compact địa phương, mà Mục 11.7 mở đầu.

## Sách khác

Mathlib có các phần tử khả nghịch của một đại số Banach như một tập mở, `Units.isOpen`, với chuỗi `NormedRing.inverse_one_sub` [@mathlib2026]. Phổ là `spectrum`, với `spectrum.nonempty`, `spectrum.isCompact` và công thức Gelfand `spectrum.pow_nnNorm_pow_one_div_tendsto_nhds_spectralRadius`. Định lý Gelfand-Mazur là `NormedRing.algEquivComplexOfComplete`. Không gian đặc trưng là `WeakDual.characterSpace`, với một instance `CompactSpace`, và biến đổi là `WeakDual.gelfandTransform`. Các C*-đại số là `CStarRing`, với `CStarRing.norm_star_mul_self`. Với một C*-đại số giao hoán, `gelfandTransform_isometry` và `gelfandTransform_bijective` cho @thm:gelf-naimark, và `gelfandStarTransform` là đẳng cấu. `IsSelfAdjoint.mem_spectrum_eq_re` và `IsStarNormal.spectralRadius_eq_nnNorm` là @prop:gelf-self-adjoint-real. Phép tính hàm liên tục là `cfc`, với định lý ánh xạ phổ `cfc_map_spectrum`. Mathlib không có dạng nào của bổ đề Wiener (@thm:gelf-wiener).
