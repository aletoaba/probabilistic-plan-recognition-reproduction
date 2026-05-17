(define (domain depots)
  (:requirements :strips)

  (:predicates
    (at ?obj ?loc)
    (on ?x ?y)
    (clear ?x)

    (available ?hoist)

    (lifting ?hoist ?crate)
  )

  (:action pickup
    :parameters (?crate ?loc ?hoist)
    :precondition (and
      (at ?crate ?loc)
      (clear ?crate)
      (available ?hoist)
    )
    :effect (and
      (lifting ?hoist ?crate)
      (not (at ?crate ?loc))
      (not (available ?hoist))
    )
  )

  (:action drop
    :parameters (?crate ?loc ?hoist)
    :precondition (lifting ?hoist ?crate)
    :effect (and
      (at ?crate ?loc)
      (available ?hoist)
      (not (lifting ?hoist ?crate))
    )
  )

  (:action stack
    :parameters (?crate1 ?crate2 ?hoist)
    :precondition (and
      (lifting ?hoist ?crate1)
      (clear ?crate2)
    )
    :effect (and
      (on ?crate1 ?crate2)
      (clear ?crate1)
      (available ?hoist)
      (not (lifting ?hoist ?crate1))
      (not (clear ?crate2))
    )
  )
)