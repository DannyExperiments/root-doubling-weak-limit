import Std

namespace RootDoubling

theorem inversePassage (size : Nat → Nat)
    (grows : ∀ ⦃a b⦄, a ≤ b → size a ≤ size b)
    (level time n : Nat)
    (crosses : level ≤ size time)
    (earliest : ∀ t, level ≤ size t → time ≤ t) :
    level ≤ size n ↔ time ≤ n := by
  constructor
  · exact earliest n
  · intro h
    exact Nat.le_trans crosses (grows h)

#print axioms inversePassage

end RootDoubling
