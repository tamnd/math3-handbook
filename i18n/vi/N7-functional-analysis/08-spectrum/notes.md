---
title: Ghi chú
source: content/N7-functional-analysis/08-spectrum/notes.md
source_hash: "4fdaadc6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1906, Hilbert nghiên cứu các dạng toàn phương theo vô hạn biến trong bài thông báo thứ tư về các phương trình tích phân [@hilbert1906]. Ông tách phổ của chúng thành một phổ điểm và một phổ liên tục, hai phần của Mục 8.3 mà toán tử nhân $M$ minh họa. Riesz nghiên cứu các phương trình $x - K x = y$ với $K$ compact, bằng chuẩn của một toán tử [@riesz1918].

Năm 1918, Toeplitz định nghĩa miền giá trị số của một ma trận và chứng minh rằng biên của nó lồi [@toeplitz1918]. Năm 1919, Hausdorff hoàn thành chứng minh rằng miền giá trị số là lồi [@hausdorff1919]. Năm 1930, von Neumann đưa ra hệ tiên đề của một không gian Hilbert trừu tượng, và xây dựng trên đó lý thuyết phổ của các toán tử tự liên hợp, kể cả các toán tử không bị chặn [@vonneumann1930].

Năm 1941, Gelfand chứng minh rằng phổ của mỗi phần tử của một vành định chuẩn phức là khác rỗng, và rằng bán kính phổ là giới hạn của $\lVert a^n \rVert^{1/n}$ [@gelfand1941]. Năm 1958, Rickart đưa ra một chứng minh sơ cấp rằng phổ khác rỗng, không dùng lý thuyết hàm biến phức [@rickart1958]. Năm 1949, Beurling mô tả các không gian con bất biến của phép dịch trên không gian Hardy [@beurling1949].

## Đi tiếp từ đây

Chương 9 chỉ ra rằng phổ của một toán tử compact là đếm được, không có điểm giới hạn nào khác $0$, và mỗi điểm khác $0$ của nó là một trị riêng. Chương 10 dùng @thm:sptr-self-adjoint và @prop:sptr-numerical-norm để chỉ ra rằng $\lVert T \rVert$ hoặc $- \lVert T \rVert$ là một trị riêng của một toán tử tự liên hợp compact $T$, bước đầu tiên của định lý phổ. Chương 11 lặp lại các chứng minh của Mục 8.4 và 8.5 trong một đại số Banach, và lý thuyết Gelfand xây dựng trên các chứng minh đó chứng minh bổ đề Wiener về chuỗi Fourier.

## Sách khác

[@brezis2011, Chapter 6] trình bày phổ của một toán tử bị chặn, phổ của một toán tử tự liên hợp nằm giữa giá trị nhỏ nhất và giá trị lớn nhất của dạng toàn phương của nó, và định lý phổ cho các toán tử tự liên hợp compact.

Mathlib có toán tử liên hợp của một toán tử bị chặn giữa các không gian Hilbert dưới dạng `ContinuousLinearMap.adjoint` [@mathlib2026]. Phổ của một phần tử của một đại số là `spectrum`, cùng với `resolventSet` và `resolvent`. Phổ compact theo `spectrum.isCompact`, và nằm trong đĩa đóng bán kính $\lVert a \rVert$ theo `spectrum.subset_closedBall_norm`. Đạo hàm của giải thức là `spectrum.hasDerivAt_resolvent_const_left`. Trong một đại số Banach phức, phổ khác rỗng theo `spectrum.nonempty`, được chứng minh bằng định lý Liouville như trong Mục 8.7. Bán kính phổ là `spectralRadius`, và công thức Gelfand là `spectrum.pow_nnNorm_pow_one_div_tendsto_nhds_spectralRadius`. Với một phần tử tự liên hợp của một C*-đại số, chẳng hạn một toán tử tự liên hợp trên một không gian Hilbert, `IsSelfAdjoint.mem_spectrum_eq_re` nói rằng các điểm của phổ là số thực.
