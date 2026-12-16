---
title: "Chia để trị trong Lean"
source: content/D12-algorithms/03-divide-conquer/08-dac-lean.md
source_hash: "2a19791a"
translator: agent
reviewed_by: ""
---

## Hệ thức truy hồi và phép biến đổi trong Lean {#sec:dac-lean-link link=F4}

Mục này nối chương với F4, và phần còn lại của cuốn sách không phụ thuộc vào nó. Thư viện của Lean có định lý Akra-Bazzi, các căn của đơn vị trong các số phức, một phép biến đổi trên các số nguyên theo môđun $N$, và phép nội suy Lagrange. Các đoạn mã dưới đây biên dịch thành một tệp với phần đầu `import Mathlib` và `set_option autoImplicit false`.

## Định lý Akra-Bazzi

Cấu trúc `AkraBazziRecurrence T g a b r` chứa các giả thiết của @def:dac-akra-bazzi-recurrence cho một hàm `T` trên các số tự nhiên. Các phần được đánh chỉ số bởi một kiểu hữu hạn `α`, các kích thước lời gọi là `r i n`, và trường `h_rec` là hệ thức truy hồi `T n = (∑ i, a i * T (r i n)) + g n` với `n` lớn. Trường `dist_r_b` nói rằng `r i n - b i * n` tăng chậm hơn `n / (log n) ^ 2`, điều này cho phép phần nguyên dưới và phần nguyên trên.

```lean
open Asymptotics Filter in
example {α : Type*} [Fintype α] [Nonempty α] {T : ℕ → ℝ} {g : ℝ → ℝ}
    {a b : α → ℝ} {r : α → ℕ → ℕ} (R : AkraBazziRecurrence T g a b r) :
    T =Θ[atTop] AkraBazziRecurrence.asympBound g a b :=
  R.isTheta_asympBound

example {T : ℕ → ℝ} {g : ℝ → ℝ} {r : Fin 2 → ℕ → ℕ}
    (R : AkraBazziRecurrence T g ![1, 1] ![1/3, 2/3] r) :
    AkraBazziRecurrence.p ![1, 1] ![1/3, 2/3] = 1 := by
  apply R.injective_sumCoeffsExp
  show ∑ i, _ * _ ^ AkraBazziRecurrence.p _ _ = ∑ i, _ * _ ^ (1 : ℝ)
  rw [R.sumCoeffsExp_p_eq_one]
  simp [Fin.sum_univ_two]
  norm_num

example : AkraBazziRecurrence.GrowsPolynomially (fun x => x) :=
  AkraBazziRecurrence.growsPolynomially_id
```

Ví dụ đầu tiên là @thm:dac-akra-bazzi. Cận `asympBound g a b n` là $n^p + n^p \sum_{u < n} g(u)/u^{p+1}$, một tổng thay cho tích phân, và `p a b` là số mũ. Ví dụ thứ hai tìm $p = 1$ cho hệ thức truy hồi của @ex:dac-third-recurrence. Thư viện chứng minh rằng $p \mapsto \sum_i a_i b_i^p$ là đơn ánh, và `sumCoeffsExp_p_eq_one` nói rằng tổng bằng 1 tại `p a b`, nên chỉ cần tổng bằng 1 tại $p = 1$. Ví dụ cuối nói rằng hàm đồng nhất có tăng trưởng đa thức, theo nghĩa của @def:dac-polynomial-growth.

## Căn của đơn vị, phép biến đổi và nội suy

```lean
open Complex in
example (n : ℕ) (hn : 1 < n) :
    ∑ k ∈ Finset.range n, exp (2 * Real.pi * I / n) ^ k = 0 :=
  (isPrimitiveRoot_exp n (by omega)).geom_sum_eq_zero hn

open Complex in
example (m : ℕ) (hm : 0 < m) :
    IsPrimitiveRoot (exp (2 * Real.pi * I / (2 * m : ℕ)) ^ 2) m :=
  (isPrimitiveRoot_exp (2 * m) (by omega)).pow (by omega) rfl

open ZMod in
example (N : ℕ) [NeZero N] (Φ : ZMod N → ℂ) :
    𝓕 (𝓕 Φ) = fun j => (N : ℂ) • Φ (-j) :=
  dft_dft Φ

example (s : Finset ℕ) (v r : ℕ → ℚ) (hv : Set.InjOn v s) (i : ℕ)
    (hi : i ∈ s) : (Lagrange.interpolate s v r).eval (v i) = r i :=
  Lagrange.eval_interpolate_at_node r hv hi

example (s : Finset ℕ) (v r : ℕ → ℚ) (hv : Set.InjOn v s) :
    (Lagrange.interpolate s v r).degree < s.card :=
  Lagrange.degree_interpolate_lt r hv
```

`Complex.isPrimitiveRoot_exp` nói rằng $e^{2\pi i/n}$ là một căn nguyên thủy bậc $n$ của đơn vị, và `IsPrimitiveRoot.geom_sum_eq_zero` cho tổng các lũy thừa của nó, sự kiện nằm sau @prop:dac-inverse-transform. Ví dụ thứ hai là @lem:dac-halving. `ZMod.dft`, viết là `𝓕`, ánh xạ một hàm $\Phi$ trên các số nguyên theo môđun $N$ tới $k \mapsto \sum_j e^{-2\pi i jk/N} \Phi(j)$. Căn của nó là $\omega^{-1}$, nghịch đảo của căn của ta. `ZMod.dft_dft` nói rằng hai lần biến đổi cho $N \Phi(-j)$, và đây là phép nghịch đảo. Hai ví dụ cuối là nửa về sự tồn tại của @prop:dac-interpolation: `Lagrange.interpolate s v r` có các giá trị `r i` tại các điểm `v i` và có bậc nhỏ hơn số điểm.

## Các chi phí

Thư viện không nói gì về số phép toán của một thuật toán. Ta có thể định nghĩa các số đếm của @thm:dac-karatsuba và @thm:dac-fft bằng các hệ thức truy hồi của chúng và giải chúng:

```lean
/-- Digit products of Karatsuba's method on `2 ^ k` digits. -/
def karatsubaCount : ℕ → ℕ
  | 0 => 1
  | k + 1 => 3 * karatsubaCount k

theorem karatsubaCount_eq (k : ℕ) : karatsubaCount k = 3 ^ k := by
  induction k with
  | zero => rfl
  | succ k ih => rw [karatsubaCount, ih, pow_succ, mul_comm]

/-- Additions of the FFT on `2 ^ k` inputs. -/
def fftAdds : ℕ → ℕ
  | 0 => 0
  | k + 1 => 2 * fftAdds k + 2 ^ (k + 1)

theorem fftAdds_eq (k : ℕ) : fftAdds k = k * 2 ^ k := by
  induction k with
  | zero => rfl
  | succ k ih => rw [fftAdds, ih, pow_succ]; ring

#eval (List.range 8).map fun k => (4 ^ k, karatsubaCount k)
-- [(1, 1), (4, 3), (16, 9), (64, 27), (256, 81), (1024, 243), (4096, 729), (16384, 2187)]
#eval (List.range 8).map fftAdds
-- [0, 2, 8, 24, 64, 160, 384, 896]
```

`#eval` đầu tiên liệt kê $n^2 = 4^k$ và $3^k$ với $n = 2^k$, hai số đếm của @fig:dac-karatsuba. Lệnh thứ hai liệt kê $n \log_2 n$. Các định nghĩa `karatsubaCount` và `fftAdds` và hai định lý của chúng là mới, và không có trong thư viện. Chúng phát biểu các số đếm của các hệ thức truy hồi, không phải của một chương trình: một chứng minh Lean rằng một chương trình thực hiện đúng ngần ấy phép toán sẽ cần một mô hình chi phí, và sẽ là công việc mới.
