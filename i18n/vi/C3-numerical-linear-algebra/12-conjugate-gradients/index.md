---
title: Phương pháp gradient liên hợp và chặn Chebyshev
source: content/C3-numerical-linear-algebra/12-conjugate-gradients/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

@fig:cgm-opening cho thấy phương pháp gradient liên hợp trên bài toán mẫu của Chương 9 với ba lưới. Ở mọi bước, sai số nằm dưới chặn $2\sigma^k$ của C1, và sau một lúc nó giảm nhanh hơn chặn. Chương này chứng minh rằng chặn đó là chặn tốt nhất mà số điều kiện có thể cho, và giải thích vì sao phương pháp vẫn vượt được nó.

::: figure fig:cgm-opening {fig=c3-cgm-opening width=0.85}
Chuẩn năng lượng của sai số của CG, chia cho giá trị đầu tiên của nó, trên hệ 5 điểm của lưới $m \times m$ với $m = 15$, $31$ và $63$ (nét liền), cùng các chặn $2/(\sigma^k + \sigma^{-k})$ của @cor:cgm-kappa-bound (nét đứt). Các sai số đạt $10^{-6}$ ở các bước 42, 83 và 166, còn các chặn $2\sigma^k$ ở các bước 74, 148 và 296.
:::

C1 đã phát biểu phương pháp gradient liên hợp cùng chặn sai số đầu tiên của nó, và A2 đã chứng minh rằng phương pháp cực tiểu hóa sai số theo chuẩn năng lượng. Ở đây ta suy ra phương pháp từ quá trình Lanczos của Chương 10. Ta chứng minh định lý min-max Chebyshev với hằng số tốt nhất và điểm cực tiểu duy nhất của nó, và biến nó thành một phép đếm số bước. Sau đó ta xem những gì chặn không nhìn thấy: các giá trị ngoại lai, các cụm, giai đoạn siêu tuyến tính, và ảnh hưởng của sai số làm tròn. Mục cuối cùng giải các bài toán bình phương tối thiểu bằng CGLS và LSQR. Các chương trình nằm trong `examples/C3/cg/`.

## Mục tiêu

Sau chương này bạn có thể:

- suy ra CG từ quá trình Lanczos và một phân tích $L D L^{\mathsf T}$, và giải thích vì sao các hướng của nó liên hợp;
- chứng minh rằng đa thức Chebyshev co giãn giải bài toán min-max trên một khoảng, và suy ra chặn $2 / (\sigma^k + \sigma^{-k})$;
- dự đoán số bước từ $\kappa$, và nói các giá trị ngoại lai và các cụm thay đổi số bước đó như thế nào;
- giải thích vì sao CG trong số học dấu phẩy động cần nhiều bước hơn, và ước lượng sai số trong khi chạy;
- giải các bài toán bình phương tối thiểu bằng CGLS và LSQR, và phát biểu tốc độ của chúng.

## Kiến thức cần có

Từ C1: [[conjugate-gradient|phương pháp gradient liên hợp]] và dạng đa thức của nó (@prop:itm-cg-polynomial, @cor:itm-cg-distinct, @thm:itm-cg-chebyshev), phương pháp đường dốc nhất (@sec:itm-descent), và các đa thức Chebyshev (@def:bap-chebyshev-t, @eq:bap-chebyshev-outside). Từ A2: [[krylov-subspace|không gian con Krylov]] và tính tối ưu của CG (@def:nla-krylov-subspace, @thm:nla-cg-optimal). Từ Chương 9: bài toán mẫu (@sec:cit-opening) và phép tăng tốc Chebyshev (@thm:cit-chebyshev-semi). Từ Chương 10: [[lanczos-iteration|quá trình Lanczos]] (@def:arn-lanczos), các giá trị Ritz (@def:arn-ritz) và định lý Paige (@thm:arn-paige). Từ Chương 5: [[golub-kahan-bidiagonalization|phép đưa về dạng hai đường chéo Golub-Kahan]] (@thm:svdc-golub-kahan).
